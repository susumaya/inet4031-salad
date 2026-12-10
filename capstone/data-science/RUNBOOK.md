# RUNBOOK: Data Science track

## What this does
Makes fake incident data, then builds 3 CSVs, 3 charts, a stats check,
and staffing numbers for Dana's report.

## One-time setup (Local VM)
1. sudo apt install -y python3 python3-venv
2. python3 -m venv ~/data-science-venv
3. ~/data-science-venv/bin/pip install -r capstone/data-science/requirements.txt

## Run it (one command)
./capstone/data-science/run_all.sh

Then run the staffing numbers:
~/data-science-venv/bin/python capstone/data-science/staffing.py

## Check it worked
- grep total_rows capstone/data-science/output/data_quality.csv   (should say 12411)
- ls capstone/data-science/output   (3 CSVs, 3 charts, stats.txt, staffing.txt, data_quality.csv)

## If something breaks
- "No such file or directory" for the venv: redo the one-time setup.
- "Permission denied" on run_all.sh: chmod +x capstone/data-science/run_all.sh
- Row count is not 12411: the generator changed. The seed is 42 in generate_data.py.
- Charts missing: run analyze.py and read the error at the bottom.

## Notes
- The data is fake and lives in a CSV file, not in the database.
- Nothing here changes the cluster, so no OpenTofu or deploy steps are needed.
