# QA Report

Author and tester: Sumaya

| # | What I check | Should be | Result |
|---|--------------|-----------|--------|
| 1 | Rows in data_quality.csv | 10,000 or more | Pass (12,411) |
| 2 | Days covered | 90 or more | Pass (119) |
| 3 | Blank categories | 0 | Pass (0) |
| 4 | Closed rows with no fix time | 0 | Pass (0) |
| 5 | Run the one command twice | Same data both times | Pass (12,411 rows both times) |
| 6 | Run the one command | 3 CSV files are made | Pass |
| 7 | Look at the 3 charts | Title, axis labels, units | Pass |
| 8 | Read the stats check | A number and one plain sentence | Pass (slope 15.0, p = 3.7e-149) |
| 9 | Read report.md | Ends with a staffing number | Pass |
