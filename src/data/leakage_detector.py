"""
Data Leakage Prevention & Audit Engine
======================================
Strictly enforces prediction cutoff time T integrity.
Detects and rejects features that violate temporal availability rules:
- Post-cutoff administrative events (e.g., graduation flags, exit codes)
- Future term examination results
- Post-dropout attendance or disciplinary actions
- Unusually high correlations with future outcome indicating target leakage
Generates automated audit reports in reports/leakage_report.html and .json.
"""

import json
import os
from typing import Dict, Any, List, Optional
import pandas as pd
import numpy as np


class LeakageDetector:
    SUSPICIOUS_KEYWORDS = [
        "graduat", "diploma", "exit_code", "dropout_date", "post_",
        "future_", "completion", "final_status", "degree", "alumni",
        "next_year", "t_plus"
    ]

    def __init__(self, max_allowed_target_corr: float = 0.85):
        self.max_allowed_target_corr = max_allowed_target_corr

    def audit_features(
        self,
        df: pd.DataFrame,
        feature_cols: List[str],
        target_col: str = "is_dropout",
        time_col: str = "school_year",
        prediction_cutoff_year: Optional[int] = None
    ) -> Dict[str, Any]:
        report: Dict[str, Any] = {
            "passed": True,
            "prediction_cutoff": prediction_cutoff_year,
            "total_features_audited": len(feature_cols),
            "flagged_features": [],
            "suspicious_correlations": [],
            "temporal_violations": []
        }

        # 1. Check feature naming for future/post-event semantics
        for col in feature_cols:
            lower_col = col.lower()
            for kw in self.SUSPICIOUS_KEYWORDS:
                if kw in lower_col:
                    report["flagged_features"].append({
                        "feature": col,
                        "keyword_matched": kw,
                        "severity": "HIGH",
                        "reason": f"Feature name contains post-cutoff keyword '{kw}'"
                    })
                    report["passed"] = False

        # 2. Check correlation with target (identifies deterministic target leakage)
        if target_col in df.columns:
            target_series = df[target_col]
            for col in feature_cols:
                if col in df.columns and np.issubdtype(df[col].dtype, np.number):
                    # Compute absolute Pearson correlation
                    valid_mask = df[col].notnull() & target_series.notnull()
                    if valid_mask.sum() > 30:
                        corr = abs(float(df.loc[valid_mask, col].corr(target_series.loc[valid_mask])))
                        if not np.isnan(corr) and corr >= self.max_allowed_target_corr:
                            report["suspicious_correlations"].append({
                                "feature": col,
                                "correlation": round(corr, 4),
                                "severity": "CRITICAL",
                                "reason": f"Correlation with target is {corr:.4f} (>= {self.max_allowed_target_corr})"
                            })
                            report["passed"] = False

        # 3. Check temporal bounds if prediction cutoff is provided
        if prediction_cutoff_year is not None and time_col in df.columns:
            future_records = df[df[time_col] > prediction_cutoff_year]
            if len(future_records) > 0:
                report["temporal_violations"].append({
                    "severity": "CRITICAL",
                    "reason": f"Found {len(future_records)} rows with {time_col} > cutoff {prediction_cutoff_year}"
                })
                report["passed"] = False

        return report

    def generate_html_report(self, report: Dict[str, Any], output_path: str = "reports/leakage_report.html") -> str:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        status_color = "#10b981" if report["passed"] else "#ef4444"
        status_text = "CLEAN (NO LEAKAGE)" if report["passed"] else "LEAKAGE DETECTED (REJECTED)"

        flagged_rows = "".join(
            f"<tr><td>{item['feature']}</td><td style='color:#dc2626;font-weight:bold'>{item['severity']}</td><td>{item['reason']}</td></tr>"
            for item in report.get("flagged_features", []) + report.get("suspicious_correlations", [])
        ) or "<tr><td colspan='3' style='text-align:center;color:#10b981'>All features passed leakage audit.</td></tr>"

        html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8"/>
    <title>Prediction-Time Leakage Audit</title>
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
        <h1>Prediction-Time Leakage Audit Report</h1>
        <p><strong>Status:</strong> <span class="badge">{status_text}</span></p>
        <p><strong>Total Features Audited:</strong> {report['total_features_audited']} | <strong>Cutoff Year:</strong> {report.get('prediction_cutoff', 'N/A')}</p>
    </div>
    <div class="card">
        <h2>Leakage Audit Findings</h2>
        <table>
            <thead><tr><th>Feature</th><th>Severity</th><th>Audit Reason</th></tr></thead>
            <tbody>{flagged_rows}</tbody>
        </table>
    </div>
</body>
</html>"""
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        json_path = output_path.replace(".html", ".json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

        return output_path
