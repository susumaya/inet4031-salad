# Architecture: Data Science track

## The problem
Dana wants to know if the Support Desk needs more than 6 agents.
This pipeline makes fake incident data, studies it, and produces a staffing number.

## Diagram
```mermaid
flowchart LR
    A[generate_data.py] --> B[incidents.csv]
    B --> C[data_quality.py]
    C --> D[data_quality.csv]
    B --> E[analyze.py]
    E --> F[3 CSVs]
    E --> G[3 charts]
    E --> H[stats.txt]
    B --> I[staffing.py]
    I --> J[staffing.txt]
    F --> K[report.md]
    G --> K
    H --> K
    J --> K
```

Everything runs on the Ubuntu VM from a Python virtualenv (~/data-science-venv).
It does not touch the k3s cluster, the database, or OpenTofu.

## What we changed and why
- Made no changes to the app, the database schema, or the cluster.
  The real tickets table has only 4 rows and no categories or resolution times,
  so the data is generated into a CSV file instead.
  Evidence: DATA.md and output/data_quality.csv.
- Added generate_data.py with a fixed seed (42) so the data is the same every run.
  Evidence: running run_all.sh twice gives 12,411 rows both times (QA test 5).
- Added run_all.sh so one command remakes the data, CSVs, charts, and stats.
  Evidence: output/ folder and docs/qa-report-final.md.
