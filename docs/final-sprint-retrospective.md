# Final Sprint Retrospective

## Individual Reflection

**What I built:**
I built a pipeline for the Applied Data Science track. A Python script makes 12,411 fake support incidents over 119 days. Then one command (run_all.sh) builds the data quality file, 3 CSVs, 3 charts, a trend test, and staffing numbers. I used those to write a report for Dana that recommends 8 to 10 agents, with the extra ones scheduled for 9am to 11am.

**What went well:**
Once the data existed, the analysis steps were small and easy to check. Running the one command twice gave the same 12,411 rows, so I knew the results were repeatable. Writing DATA.md before the generator helped me decide what patterns to plant.

**What was hard or confusing:**
At first I did not understand where the data would come from, because my tickets table only had 4 rows. I learned that I had to generate it myself and say so honestly. Git was also confusing. I made commits on the wrong branch a couple of times and merged pull requests late, so my files were not on master yet. I fixed this by checking git status and the pull request page before moving on.

**What I would do differently:**
I would make the fake data less perfect. The category counts are almost equal and the weekly growth is a straight line, so the charts are tidier than real data would be. I would also ask what handling time per incident is realistic, since my 10 minute guess changes the staffing answer a lot.

**What I learned about making a project rebuildable:**
I rebuilt the project on a new VM using only my README and RUNBOOK, and it worked. The gap log shows what the README had missed: the VirtualBox settings, the network ports, turning on SSH, the GitHub sign-in, and running setup from inside the repo folder. I now write down every command and setting as I go, because I could not remember all of them during the rebuild.
