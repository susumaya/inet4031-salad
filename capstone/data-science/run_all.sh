#!/bin/bash
# one command to remake everything: data, quality check, CSVs, charts, stats
set -e
cd "$(dirname "$0")/../.."
python3 capstone/data-science/generate_data.py
~/data-science-venv/bin/python capstone/data-science/data_quality.py
~/data-science-venv/bin/python capstone/data-science/analyze.py
~/data-science-venv/bin/python capstone/data-science/staffing.py
echo "Done. Files are in capstone/data-science/output"
