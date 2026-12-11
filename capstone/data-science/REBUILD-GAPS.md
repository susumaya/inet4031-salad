# Rebuild Gap Log

VM: new VirtualBox VM (INET4031-REBUILD)

| # | Step | What happened | Root cause | Fix |
|---|------|---------------|------------|-----|
| 1 | Make the VM | Had to look up settings on the old VM | README had no VirtualBox settings | Added to README: 2 CPUs, 4096 MB, 40 GB disk, PIIX3, ubuntu-26.04.1 ISO |
| 2 | Network | Needed 2 adapters and port rules | README did not list them | Added to README: Adapter 1 NAT with SSH 2222 to 22 and App 8080 to 8080, Adapter 2 Host-only |
| 3 | Ubuntu install | Installer choices were not written down | README did not say to install OpenSSH server or which username to use | Added to README: username susus, check Install OpenSSH server |
| 4 | SSH | Connection refused | SSH service was installed but disabled | Added to README: sudo systemctl enable --now ssh |
| 5 | SSH | Host key warning | New VM has a new key on the same address | Added to README: ssh-keygen -R "[127.0.0.1]:2222" |
| 6 | Tools | Nothing was installed on the new VM | README had no apt install or GitHub sign-in steps | Added to README: apt update, install git gh python3 python3-venv, gh auth login, git config |
| 7 | gh auth login | Could not open a browser on the server | No desktop on the VM | Added to README: open the link on the laptop and type the code |
| 8 | Hostname | New VM was named susu1, old VM was susu | Hostname was not written down | Renamed with sudo hostnamectl set-hostname susu, added to README |
| 9 | Setup | pip could not find requirements.txt | I ran it from my home folder, not the repo folder | Added to README: cd inet4031-salad before the setup commands |

## What we would do differently
I would write the VirtualBox settings and install steps in the README while I set up the first VM, not discover them during the rebuild. This track only needs Python and git, so the cluster steps from Weeks 4 to 9 were not needed.
