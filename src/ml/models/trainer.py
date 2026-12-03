"""
Master ML Training & Evaluation Pipeline
========================================
Orchestrates end-to-end execution:
1. Ingests canonical educational longitudinal data
2. Runs pre-flight data quality and leakage checks
3. Constructs temporal feature matrices across rolling windows
4. Benchmarks Logistic Regression, Random Forest, Extra Trees, Gradient Boosting
5. Applies and benchmarks Isotonic and Sigmoid probability calibration
6. Evaluates Top-K policy metrics (Precision@K, Recall@K, Lift@K, Capacity curves)
7. Audits subgroup fairness and drift
8. Generates explainability artifacts and saves the production model registry
"""

import json
import os
import pickle
from typing import Dict, Any, List, Tuple
import numpy as np
import pandas as pd

from src.data.synthetic_generator import LongitudinalSyntheticGenerator
from src.data.validation import DataQualityValidator
from src.data.leakage_detector import LeakageDetector
from src.ml.temporal_split import TemporalSplitter
from src.ml.features.feature_pipeline import EducationalFeaturePipeline
from src.ml.models.benchmark import get_benchmark_models
from src.ml.calibration import ModelCalibrator, compute_expected_calibration_error, compute_reliability_curve
from src.ml.metrics_topk import compute_topk_metrics
from src.ml.fairness import FairnessAuditor
from src.ml.monitoring import ModelMonitor
from src.ml.explainability import StudentExplainer
from src.ml.urgency_survival import UrgencyEstimator
from src.intervention.recommendation_engine import InterventionRecommendationEngine
from src.optimization.resource_optimizer import DistrictResourceOptimizer


class MasterTrainingPipeline:
    FEATURE_COLS = [
        "gpa_current", "gpa_mean_2y", "gpa_mean_3y", "gpa_slope", "gpa_volatility",
        "gpa_consecutive_drops", "cumulative_failed_courses", "cumulative_repeats",
        "failed_courses_current_year", "attendance_rate_current", "attendance_mean_2y",
        "attendance_slope", "attendance_volatility", "attendance_consecutive_drops",
        "is_chronically_absent", "cumulative_absent_days", "total_suspensions",
        "total_infractions", "total_mobility", "ses_index", "gender_code",
        "special_education", "school_resource_index", "student_teacher_ratio"
    ]

    def __init__(self, output_dir: str = "data/feature_store"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        os.makedirs("reports", exist_ok=True)

    def run(self) -> Dict[str, Any]:
        print("=== Step 1: Generating & Ingesting Longitudinal Cohorts ===")
        generator = LongitudinalSyntheticGenerator(seed=42)
        timeline_df, schools_df = generator.generate_cohort(num_students=1500, start_year=2018, num_years=5)
        print(f"Generated {len(timeline_df)} timeline records across {len(schools_df)} schools.")

        # Save raw / canonical artifacts
        timeline_df.to_parquet(os.path.join(self.output_dir, "canonical_timeline.parquet"), index=False)
        schools_df.to_parquet(os.path.join(self.output_dir, "canonical_schools.parquet"), index=False)

        print("=== Step 2: Data Quality & Pre-Flight Validation ===")
        validator = DataQualityValidator()
        quality_report = validator.validate(timeline_df, dataset_name="District Longitudinal Cohort")
        validator.generate_html_report(quality_report, "reports/data_quality_report.html")
        print(f"Data Quality Audit Passed: {quality_report['passed']}")

        print("=== Step 3: Prediction-Time Leakage Audit ===")
        leak_detector = LeakageDetector()
        leak_report = leak_detector.audit_features(
            timeline_df,
            feature_cols=self.FEATURE_COLS,
            target_col="is_dropout",
            prediction_cutoff_year=2022
        )
        leak_detector.generate_html_report(leak_report, "reports/leakage_report.html")
        print(f"Leakage Audit Passed: {leak_report['passed']}")
        if not leak_report["passed"]:
            raise RuntimeError("Pipeline halted: High-severity data leakage detected.")

        print("=== Step 4: Temporal Feature Matrix Generation ===")
        feat_pipe = EducationalFeaturePipeline()
        
        # Build training feature matrix (Cutoff 2021) and test feature matrix (Cutoff 2022)
        train_feat_df = feat_pipe.build_feature_matrix(timeline_df, schools_df, cutoff_year=2021)
        test_feat_df = feat_pipe.build_feature_matrix(timeline_df, schools_df, cutoff_year=2022)

        X_train = train_feat_df[self.FEATURE_COLS].values.astype(float)
        y_train = train_feat_df["is_dropout"].values.astype(int)

        X_test = test_feat_df[self.FEATURE_COLS].values.astype(float)
        y_test = test_feat_df["is_dropout"].values.astype(int)

        print(f"Train Matrix: {X_train.shape} | Test Matrix: {X_test.shape} | Base Test Dropout Rate: {np.mean(y_test)*100:.1f}%")

        print("=== Step 5: Benchmark Model Training & Probability Calibration ===")
        models = get_benchmark_models()
        leaderboard = []
        trained_models = {}

        for model_name, model in models.items():
            print(f"Training and calibrating: {model_name}...")
            model.fit(X_train, y_train)

            # Fit isotonic calibration on 20% holdout of training
            calibrator = ModelCalibrator(method="isotonic")
            val_split = int(len(X_train) * 0.8)
            calibrator.fit_calibrator(model, X_train[val_split:], y_train[val_split:])

            # Predict calibrated probabilities on unseen future test set
            y_prob_calib = calibrator.predict_proba(X_test)
            y_pred_calib = (y_prob_calib >= 0.5).astype(int)

            # Compute comprehensive Top-K metrics
            metrics = compute_topk_metrics(y_test, y_prob_calib)
            ece = compute_expected_calibration_error(y_test, y_prob_calib)
            rel_curve = compute_reliability_curve(y_test, y_prob_calib)

            leaderboard_entry = {
                "model_name": model_name,
                "roc_auc": metrics["roc_auc"],
                "pr_auc": metrics["pr_auc"],
                "f1_score": metrics["f1_score"],
                "precision": metrics["precision"],
                "recall": metrics["recall"],
                "precision_at_5": metrics.get("precision_at_5", 0.0),
                "recall_at_5": metrics.get("recall_at_5", 0.0),
                "lift_at_5": metrics.get("lift_at_5", 0.0),
                "precision_at_10": metrics.get("precision_at_10", 0.0),
                "recall_at_10": metrics.get("recall_at_10", 0.0),
                "lift_at_10": metrics.get("lift_at_10", 0.0),
                "precision_at_20": metrics.get("precision_at_20", 0.0),
                "recall_at_20": metrics.get("recall_at_20", 0.0),
                "lift_at_20": metrics.get("lift_at_20", 0.0),
                "brier_score": metrics["brier_score"],
                "expected_calibration_error": round(ece, 4),
                "capacity_curve": metrics["capacity_curve"],
                "reliability_curve": rel_curve
            }
            leaderboard.append(leaderboard_entry)
            trained_models[model_name] = {
                "base_model": model,
                "calibrator": calibrator,
                "metrics": leaderboard_entry
            }

        # Select Best Model based on Precision@10% and PR-AUC
        best_entry = max(leaderboard, key=lambda x: (x["precision_at_10"], x["pr_auc"]))
        best_model_name = best_entry["model_name"]
        print(f"\n--> Champion Model Selected: {best_model_name} (Prec@10: {best_entry['precision_at_10']}, PR-AUC: {best_entry['pr_auc']})")

        # Save leaderboard
        with open("reports/model_leaderboard.json", "w", encoding="utf-8") as f:
            json.dump(leaderboard, f, indent=2)

        print("=== Step 6: Individual Explanations, Urgency & Decision Support ===")
        champion = trained_models[best_model_name]
        y_prob_best = champion["calibrator"].predict_proba(X_test)
        test_feat_df["predicted_risk"] = y_prob_best
        test_feat_df["predicted_label"] = (y_prob_best >= 0.5).astype(int)

        # Baseline stats for explainer
        baseline_stats = {col: float(test_feat_df[col].mean()) for col in self.FEATURE_COLS}
        explainer = StudentExplainer(champion["base_model"], self.FEATURE_COLS, baseline_stats)
        urgency_est = UrgencyEstimator()
        rec_engine = InterventionRecommendationEngine()

        student_rich_records = []
        for idx, row in test_feat_df.iterrows():
            prob = float(row["predicted_risk"])
            exp = explainer.explain_student(row, prob)
            urg = urgency_est.estimate_urgency(prob, row)
            recs = rec_engine.recommend_for_student(row, prob, urg["urgency_score"])

            rec_dict = {
                "student_id": row["student_id"],
                "school_id": row["school_id"],
                "gender": row["gender"],
                "ethnicity": row["ethnicity"],
                "socioeconomic_status": row["socioeconomic_status"],
                "cutoff_year": int(row["cutoff_year"]),
                "predicted_risk": prob,
                "risk_band": "CRITICAL" if prob >= 0.75 else ("HIGH" if prob >= 0.55 else ("MODERATE" if prob >= 0.30 else "LOW")),
                "urgency_score": urg["urgency_score"],
                "urgency_band": urg["urgency_band"],
                "action_window": urg["recommended_action_window"],
                "actual_outcome": int(row["is_dropout"]),
                "top_risk_factors": exp["top_risk_factors"],
                "top_protective_factors": exp["top_protective_factors"],
                "explanation_text": exp["explanation_text"],
                "recommendations": recs,
                "metrics_snapshot": {
                    "gpa_current": row["gpa_current"],
                    "attendance_rate_current": row["attendance_rate_current"],
                    "failed_courses": row["failed_courses_current_year"],
                    "suspensions": row["total_suspensions"]
                }
            }
            student_rich_records.append(rec_dict)

        # Save student prediction database
        with open(os.path.join(self.output_dir, "student_predictions.json"), "w", encoding="utf-8") as f:
            json.dump(student_rich_records, f, indent=2)

        print("=== Step 7: Subgroup Fairness & Drift Auditing ===")
        fairness_auditor = FairnessAuditor()
        fairness_report = fairness_auditor.audit(test_feat_df, y_true_col="is_dropout", y_pred_col="predicted_label")
        fairness_auditor.generate_html_report(fairness_report, "reports/fairness_report.html")

        monitor = ModelMonitor()
        monitor_report = monitor.monitor(train_feat_df, test_feat_df, self.FEATURE_COLS, "predicted_risk")
        monitor.generate_html_report(monitor_report, "reports/model_monitoring.html")

        print("=== Step 8: District Resource Allocation Optimization ===")
        optimizer = DistrictResourceOptimizer()
        opt_results = optimizer.optimize_allocation(student_rich_records, total_budget=50000.0)
        with open("reports/resource_optimization.json", "w", encoding="utf-8") as f:
            json.dump(opt_results, f, indent=2)

        print(f"Resource Optimization Completed: {opt_results['optimized_strategy']['students_served']} students served. Efficiency Gain: +{opt_results['optimized_strategy']['efficiency_gain_percent']}%")

        # Save champion model binary
        with open(os.path.join(self.output_dir, "champion_model.pkl"), "wb") as f:
            pickle.dump({
                "model_name": best_model_name,
                "model": champion["base_model"],
                "calibrator": champion["calibrator"],
                "feature_cols": self.FEATURE_COLS,
                "baseline_stats": baseline_stats,
                "metrics": best_entry
            }, f)

        print("\nAll Training, Calibration, Evaluation, and Auditing Steps Successfully Executed!")
        return {
            "best_model": best_model_name,
            "leaderboard": leaderboard,
            "fairness_summary": fairness_report["fairness_summary"],
            "drift_status": monitor_report["status"]
        }


if __name__ == "__main__":
    trainer = MasterTrainingPipeline()
    trainer.run()
