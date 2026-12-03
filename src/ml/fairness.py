"""
Algorithmic Fairness & Subgroup Disparity Auditor
=================================================
Performs demographic and subgroup fairness audits in the spirit of Aequitas (DSSG El Salvador):
- True Positive Rate (TPR / Recall) Parity
- False Positive Rate (FPR) Parity
- Positive Predictive Value (PPV / Precision) Parity
- Statistical Parity (Selection Rate)
- Disparity Ratios relative to baseline reference groups

Generates reports/fairness_report.html and .json.
"""

from typing import Dict, Any, List
import json
import os
import numpy as np
import pandas as pd
from sklearn.metrics import recall_score, precision_score


class FairnessAuditor:
    def __init__(self, protected_attributes: List[str] = None):
        self.protected_attributes = protected_attributes or ["gender", "ethnicity", "socioeconomic_status"]

    def audit(
        self,
        df: pd.DataFrame,
        y_true_col: str = "is_dropout",
        y_pred_col: str = "predicted_label",
        y_prob_col: str = "predicted_risk"
    ) -> Dict[str, Any]:
        report: Dict[str, Any] = {
            "overall_metrics": {},
            "subgroup_audits": {},
            "disparity_ratios": {},
            "fairness_summary": []
        }

        y_true = df[y_true_col].values.astype(int)
        y_pred = df[y_pred_col].values.astype(int)

        # Overall metrics
        report["overall_metrics"] = {
            "total_samples": int(len(df)),
            "overall_tpr": round(float(recall_score(y_true, y_pred, zero_division=0)), 4),
            "overall_ppv": round(float(precision_score(y_true, y_pred, zero_division=0)), 4),
            "overall_selection_rate": round(float(np.mean(y_pred)), 4)
        }

        for attr in self.protected_attributes:
            if attr not in df.columns:
                continue

            subgroups = sorted(df[attr].dropna().unique())
            group_metrics: Dict[str, Dict[str, float]] = {}

            for grp in subgroups:
                grp_mask = df[attr] == grp
                grp_true = y_true[grp_mask]
                grp_pred = y_pred[grp_mask]

                if len(grp_true) == 0:
                    continue

                tpr = float(recall_score(grp_true, grp_pred, zero_division=0))
                ppv = float(precision_score(grp_true, grp_pred, zero_division=0))
                
                # False positive rate: FP / (FP + TN)
                neg_mask = grp_true == 0
                fpr = float(np.sum((grp_pred == 1) & neg_mask) / np.sum(neg_mask)) if np.sum(neg_mask) > 0 else 0.0
                sel_rate = float(np.mean(grp_pred))

                group_metrics[str(grp)] = {
                    "count": int(np.sum(grp_mask)),
                    "tpr_recall": round(tpr, 4),
                    "fpr": round(fpr, 4),
                    "ppv_precision": round(ppv, 4),
                    "selection_rate": round(sel_rate, 4)
                }

            report["subgroup_audits"][attr] = group_metrics

            # Disparities relative to majority group
            if group_metrics:
                ref_group = max(group_metrics.keys(), key=lambda g: group_metrics[g]["count"])
                ref_tpr = group_metrics[ref_group]["tpr_recall"]
                
                disparities = {}
                for g, m in group_metrics.items():
                    disp = round(m["tpr_recall"] / max(0.01, ref_tpr), 3) if ref_tpr > 0 else 1.0
                    disparities[g] = {
                        "tpr_disparity_vs_ref": disp,
                        "reference_group": ref_group
                    }
                    if disp < 0.80 or disp > 1.25:
                        report["fairness_summary"].append(
                            f"Disparity Alert: Group '{g}' for attribute '{attr}' has TPR ratio {disp} relative to reference group '{ref_group}'."
                        )

                report["disparity_ratios"][attr] = disparities

        if not report["fairness_summary"]:
            report["fairness_summary"].append("All audited subgroups are within acceptable parity tolerance bounds (0.80 - 1.25).")

        return report

    def generate_html_report(self, report: Dict[str, Any], output_path: str = "reports/fairness_report.html") -> str:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        tables_html = ""
        for attr, grps in report.get("subgroup_audits", {}).items():
            rows = ""
            for grp_name, metrics in grps.items():
                rows += f"""<tr>
                    <td>{grp_name}</td>
                    <td>{metrics['count']:,}</td>
                    <td>{metrics['tpr_recall']*100:.1f}%</td>
                    <td>{metrics['fpr']*100:.1f}%</td>
                    <td>{metrics['ppv_precision']*100:.1f}%</td>
                    <td>{metrics['selection_rate']*100:.1f}%</td>
                </tr>"""

            tables_html += f"""
            <h3>Protected Attribute: {attr.upper()}</h3>
            <table>
                <thead><tr><th>Subgroup</th><th>Count</th><th>Recall (TPR)</th><th>FPR</th><th>Precision (PPV)</th><th>Selection Rate</th></tr></thead>
                <tbody>{rows}</tbody>
            </table>
            """

        summary_items = "".join(f"<li>{s}</li>" for s in report.get("fairness_summary", []))

        html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8"/>
    <title>Algorithmic Fairness Audit</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; margin: 40px; background: #f8fafc; color: #1e293b; }}
        .card {{ background: white; padding: 24px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 24px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 12px; }}
        th, td {{ padding: 8px; border: 1px solid #e2e8f0; text-align: left; }}
        th {{ background: #f1f5f9; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>Algorithmic Fairness & Subgroup Parity Audit</h1>
        <p>Overall Audited Students: {report['overall_metrics'].get('total_samples', 0):,} | Overall Recall: {report['overall_metrics'].get('overall_tpr', 0)*100:.1f}% | Overall Precision: {report['overall_metrics'].get('overall_ppv', 0)*100:.1f}%</p>
    </div>
    <div class="card">
        <h2>Fairness Findings & Parity Summary</h2>
        <ul>{summary_items}</ul>
    </div>
    <div class="card">
        <h2>Subgroup Performance Metrics</h2>
        {tables_html}
    </div>
</body>
</html>"""
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html)

        json_path = output_path.replace(".html", ".json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

        return output_path
