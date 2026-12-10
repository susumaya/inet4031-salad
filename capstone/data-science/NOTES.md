# Notes

## The problem
Dana wants to know if the Support Desk needs more than 6 agents.
I make fake incident data, study it, and give her a staffing number.

## Commands that worked
1. sudo apt install -y python3 python3-venv
2. python3 -m venv ~/data-science-venv
3. ~/data-science-venv/bin/pip install pandas matplotlib scipy csvkit
4. python3 capstone/data-science/generate_data.py
5. ~/data-science-venv/bin/python capstone/data-science/data_quality.py
6. ./capstone/data-science/run_all.sh   (the one command: data, quality check, 3 CSVs, 3 charts, stats)
