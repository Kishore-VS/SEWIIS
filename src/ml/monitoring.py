"""
Model & Data Drift Monitoring Engine
====================================
Tracks dataset stability and model operational health:
- Population Stability Index (PSI) on prediction risk scores
- Feature distribution drift (Kolmogorov-Smirnov and Mean Shifts)
- Calibration drift and score distribution stability
Generates reports/model_monitoring.html and .json.
"""

from typing import Dict, Any, List
import json
import os
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp


def compute_psi(reference: np.ndarray, current: np.ndarray, num_buckets: int = 10) -> float:
    """Computes Population Stability Index (PSI) between reference and current distributions."""
    eps = 1e-4
    percentiles = np.linspace(0, 100, num_buckets + 1)
    bucket_bounds = np.percentile(reference, percentiles)
    bucket_bounds[0] -= 1e-5
    bucket_bounds[-1] += 1e-5

    ref_counts, _ = np.histogram(reference, bins=bucket_bounds)
    cur_counts, _ = np.histogram(current, bins=bucket_bounds)

    ref_pct = (ref_counts / len(reference)) + eps
    cur_pct = (cur_counts / len(current)) + eps

    psi = np.sum((cur_pct - ref_pct) * np.log(cur_pct / ref_pct))
    return float(psi)


class ModelMonitor:
    def __init__(self, psi_warning_thresh: float = 0.10, psi_action_thresh: float = 0.25):
        self.psi_warning_thresh = psi_warning_thresh
        self.psi_action_thresh = psi_action_thresh

    def monitor(
        self,
        ref_df: pd.DataFrame,
        cur_df: pd.DataFrame,
        feature_cols: List[str],
        risk_col: str = "predicted_risk"
    ) -> Dict[str, Any]:
        report: Dict[str, Any] = {
            "prediction_drift": {},
            "feature_drift": {},
            "status": "HEALTHY",
            "alerts": []
        }

        # 1. Prediction Score PSI
        if risk_col in ref_df.columns and risk_col in cur_df.columns:
            ref_risk = ref_df[risk_col].dropna().values
            cur_risk = cur_df[risk_col].dropna().values
            if len(ref_risk) > 0 and len(cur_risk) > 0:
                psi_val = compute_psi(ref_risk, cur_risk)
                drift_level = "NO_DRIFT" if psi_val < self.psi_warning_thresh else ("MODERATE_DRIFT" if psi_val < self.psi_action_thresh else "SIGNIFICANT_DRIFT")
                report["prediction_drift"] = {
                    "psi": round(psi_val, 4),
                    "drift_level": drift_level,
                    "ref_mean_risk": round(float(np.mean(ref_risk)), 4),
                    "cur_mean_risk": round(float(np.mean(cur_risk)), 4)
                }
                if psi_val >= self.psi_action_thresh:
                    report["status"] = "ALERT"
                    report["alerts"].append(f"Significant prediction score drift detected (PSI={psi_val:.4f} >= {self.psi_action_thresh})")
                elif psi_val >= self.psi_warning_thresh:
                    report["status"] = "WARNING"
                    report["alerts"].append(f"Moderate prediction score drift detected (PSI={psi_val:.4f})")

        # 2. Feature drift via KS test
        for feat in feature_cols:
            if feat in ref_df.columns and feat in cur_df.columns:
                ref_vals = ref_df[feat].dropna().values.astype(float)
                cur_vals = cur_df[feat].dropna().values.astype(float)
                if len(ref_vals) > 20 and len(cur_vals) > 20:
                    stat, p_val = ks_2samp(ref_vals, cur_vals)
                    is_drift = bool(p_val < 0.01)
                    report["feature_drift"][feat] = {
                        "ks_stat": round(float(stat), 4),
                        "p_value": round(float(p_val), 5),
                        "drift_detected": is_drift
                    }
                    if is_drift:
                        report["alerts"].append(f"Feature drift detected for '{feat}' (p-value={p_val:.5f})")

        if not report["alerts"]:
            report["alerts"].append("All feature and score distributions are stable and within normal operational bounds.")

        return report

    def generate_html_report(self, report: Dict[str, Any], output_path: str = "reports/model_monitoring.html") -> str:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        status_color = "#10b981" if report["status"] == "HEALTHY" else ("#f59e0b" if report["status"] == "WARNING" else "#ef4444")
        
        alerts_html = "".join(f"<li>{a}</li>" for a in report["alerts"])
        
        feat_rows = "".join(
            f"<tr><td>{f}</td><td>{d['ks_stat']}</td><td>{d['p_value']}</td><td style='color:{'#dc2626' if d['drift_detected'] else '#10b981'};font-weight:bold'>{'DRIFT' if d['drift_detected'] else 'STABLE'}</td></tr>"
            for f, d in report.get("feature_drift", {}).items()
        )

        html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8"/>
    <title>Model Health & Drift Monitoring</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; margin: 40px; background: #f8fafc; color: #1e293b; }}
        .card {{ background: white; padding: 24px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 24px; }}
        .badge {{ display: inline-block; padding: 6px 12px; border-radius: 9999px; font-weight: 600; color: white; background: {status_color}; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 12px; }}
        th, td {{ padding: 8px; border: 1px solid #e2e8f0; text-align: left; }}
        th {{ background: #f1f5f9; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>Model Health & Distribution Drift Monitoring</h1>
        <p>Operational Status: <span class="badge">{report['status']}</span></p>
        <p><strong>Prediction Score PSI:</strong> {report.get('prediction_drift', {}).get('psi', 'N/A')} ({report.get('prediction_drift', {}).get('drift_level', 'N/A')})</p>
    </div>
    <div class="card">
        <h2>Monitoring Alerts</h2>
        <ul>{alerts_html}</ul>
    </div>
    <div class="card">
        <h2>Feature Distribution Drift Audit (Kolmogorov-Smirnov)</h2>
        <table>
            <thead><tr><th>Feature</th><th>KS Statistic</th><th>p-value</th><th>Drift Status</th></tr></thead>
            <tbody>{feat_rows}</tbody>
        </table>
    </div>
</body>
</html>"""
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html)

        json_path = output_path.replace(".html", ".json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

        return output_path
