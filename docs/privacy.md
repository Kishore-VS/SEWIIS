# Privacy, Ethics, and Student Safety Guidelines

This system operates under strict educational privacy and ethical mandates:

## 1. Ethical Principles
- **Decision Support, Not Autonomous Authority**: The platform generates probabilistic risk and urgency estimates to assist human educators; it never automates adverse decisions.
- **Non-Stigmatizing Communication**: Terminology consistently reframes predictions around student support needs ("Elevated predicted risk", "In need of academic outreach") rather than deficit labeling ("Problem student", "Definite dropout").
- **Protective Factor Salience**: The UI always presents protective buffers alongside risk drivers to avoid confirmation bias.

## 2. Privacy & Compliance (FERPA / GDPR)
- **De-Identification**: Raw PII (names, SSNs, residential addresses) is excluded from feature matrices.
- **Role-Based Access Control**: Counselors view their caseload; principals view school aggregates; researchers view anonymized benchmark metrics.
- **Audit Logging**: Every model prediction run and data access request is recorded with timestamp, model version, and feature cutoff.
