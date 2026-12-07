# Solar Cell Maintenance Handbook (SM-01)

A comprehensive technical repository covering **Preventive Maintenance (PM)**, **Root Cause Analysis (RCA)**, **Pneumatics & Vacuum Systems**, **Industrial Safety (LOTO/5S)**, and **Solar Cell Manufacturing Equipment** for Mechanical Maintenance Engineers.

## Repository Structure

- **[01-interview-preparation](./01-interview-preparation/)**
  - `technical-terms-glossary.md` – Core mechanical & maintenance definitions
  - `mock-interview-qa.md` – Scenario-based interview questions & structured answers
  - `pocket-revision-sheet.md` – Quick mobile cheat sheet for formulas, valves & LOTO
- **[02-solar-manufacturing-process](./02-solar-manufacturing-process/)**
  - `cell-production-line-overview.md` – 8-stage solar cell line workflow & equipment
  - `pecvd-vacuum-systems.md` – Vacuum pump, O-ring & leak-rate troubleshooting
- **[03-maintenance-sops-and-checklists](./03-maintenance-sops-and-checklists/)**
  - `preventive-maintenance-checklist.md` – Daily, weekly, and monthly PM schedules
  - `pneumatic-troubleshooting-guide.md` – FRL units, solenoid valves & wafer suction cups
  - `bearing-and-conveyor-inspection.md` – Bearing diagnostics, belt tensioning & shaft alignment
- **[04-safety-and-metrics](./04-safety-and-metrics/)**
  - `loto-6-step-procedure.md` – Mandatory Lockout/Tagout & PTW safety rules
  - `5s-shop-floor-audit.md` – Cleanroom 5S workplace standards
  - `mttr-mtbf-oee-calculator.py` – Python CLI tool to compute reliability metrics
- **[05-templates](./05-templates/)**
  - `5-why-rca-template.md` – Standard breakdown investigation template
  - `spare-parts-abc-inventory.csv` – Critical spare parts classification sheet

## Quick Start (Python Calculator)
Run the reliability metrics calculator locally:
```bash
python 04-safety-and-metrics/mttr-mtbf-oee-calculator.py
```




# solar-cell-maintenance-handbook
Technical reference, Preventive Maintenance (PM) checklists, RCA templates, and interview preparation guide for Solar Cell Manufacturing Maintenance Engineers (SM-01).

```
solar-cell-maintenance-handbook/
├── README.md
├── LICENSE
├── .gitignore
├── 01-interview-preparation/
│   ├── technical-terms-glossary.md
│   ├── mock-interview-qa.md
│   └── pocket-revision-sheet.md
├── 02-solar-manufacturing-process/
│   ├── cell-production-line-overview.md
│   └── pecvd-vacuum-systems.md
├── 03-maintenance-sops-and-checklists/
│   ├── preventive-maintenance-checklist.md
│   ├── pneumatic-troubleshooting-guide.md
│   └── bearing-and-conveyor-inspection.md
├── 04-safety-and-metrics/
│   ├── loto-6-step-procedure.md
│   ├── 5s-shop-floor-audit.md
│   └── mttr-mtbf-oee-calculator.py
└── 05-templates/
    ├── 5-why-rca-template.md
    └── spare-parts-abc-inventory.csv
```
