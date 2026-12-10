# inet4031-salad

INET 4031 labs and capstone.

## How to run this (Data Science capstone)

This makes fake incident data, then builds 3 CSVs, 3 charts, a stats check,
and staffing numbers for Dana's report. It runs on the Ubuntu VM and does not
touch the cluster or database.

1. Install Python tools (once):
   - sudo apt install -y python3 python3-venv
   - python3 -m venv ~/data-science-venv
   - ~/data-science-venv/bin/pip install -r capstone/data-science/requirements.txt
2. Run everything:
   - ./capstone/data-science/run_all.sh
   - ~/data-science-venv/bin/python capstone/data-science/staffing.py
3. Check it worked: grep total_rows capstone/data-science/output/data_quality.csv
   (should say 12411).

Results are in capstone/data-science/output/. The report is capstone/data-science/report.md.
More detail: capstone/data-science/RUNBOOK.md and ARCHITECTURE.md.
