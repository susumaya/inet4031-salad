# Support Desk Staffing Report

**Recommendation: add 2 to 4 agents (8 to 10 total), scheduled for 9am to 11am.**

## The question
Dana asked: does the Support Desk need more than its 6 agents? We looked at incident volume, resolution times, and which hours are busiest.

## What we found
1. **Volume is growing.** Weekly incidents rise by about 15 per week (p-value far below 0.001), so this is not chance. It does not tell us why volume is growing. (chart_weekly_volume.png)
2. **Some incidents take much longer.** Logins close in about 1 hour (median) and Printers in 2, but Network takes about 9 hours, and 1 in 10 Network incidents takes 45 hours or more. (chart_resolution_time.png, resolution_by_category.csv)
3. **No category dominates.** Incident counts are close across all 5 categories (about 2,400 to 2,550 each), so the desk's work is spread evenly. (chart_busiest_categories.png)

## How we got the number
- Last 4 weeks: about 164 incidents per weekday.
- Each incident takes about 10 minutes of hands-on work, and agents spend about 70% of each hour on incidents.
- Average hour: 164 / 9 hours = 18 incidents per hour. 18 x 10 minutes = 3.0 hours of work, divided by 0.70 = 4.3, so 5 agents.
- Busiest hour (10am, 23% of the day): 164 x 0.23 = 38 incidents. 38 x 10 minutes = 6.3 hours of work, divided by 0.70 = 9.2, so 10 agents.

## If volume grows 20%
An average hour needs 6 agents, and the 10am hour needs 11. The current 6 agents would be at the limit all day and well short in the morning.

## Assumptions and limits
- **All data is synthetic.** No real customer names or personal data. We planted the patterns ourselves: weekly growth of 15 incidents, busier mornings, and slower resolution for Network and Dispatch app. The analysis shows the method works, not what is true at Harborlight.
- The 10-minutes-per-incident and 70% busy figures are guesses. Resolution time is how long an incident stays open, not how long an agent works on it. If real handling time is 15 minutes, the numbers rise by half.
- Real data would be messier, and categories would not be this evenly split.

## Recommendation
Add 2 to 4 agents (8 to 10 total) and schedule them for 9am to 11am, when the desk is busiest. Keep the current 6 for the rest of the day. Watch Network and Dispatch app incidents, which take the longest to close.
