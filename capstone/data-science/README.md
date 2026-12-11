

# INET 4031 Capstone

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

## Rebuild on a fresh VM (Data Science capstone)

1. VirtualBox: Ubuntu Server 26.04.1 ISO, 2 CPUs, 4096 MB memory, 40 GB disk.
   Adapter 1 is NAT with port rules SSH (2222 to 22) and App (8080 to 8080).
   Adapter 2 is Host-only.
2. In the installer, use username susus and check Install OpenSSH server.
3. In the VM: sudo systemctl enable --now ssh
4. On the laptop: ssh-keygen -R "[127.0.0.1]:2222" then ssh -p 2222 susus@127.0.0.1
5. sudo apt update
6. sudo apt install -y git gh python3 python3-venv
7. gh auth login (open the link on your laptop and type the code)
8. git config --global user.name "Your Name" and git config --global user.email "you@example.com"
9. gh repo clone susumaya/inet4031-salad
10. cd inet4031-salad
11. Then follow "How to run this" above. The proof of life is total_rows,12411.


