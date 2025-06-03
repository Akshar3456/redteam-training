# 🔥 Red Team Cheatsheet

## Enumeration
nmap -sC -sV -oN scan.txt [IP]
ffuf -u https://target/FUZZ -w wordlist.txt

## Privilege Escalation
sudo -l
find / -perm -4000 2>/dev/null

## Web Exploits
python3 -m http.server
curl -X POST -d 'cmd=id' http://target

⚙️ TOOLKIT SETUP FOR SHADOW OPS
You’ll be using these daily, so let’s make sure they’re installed, configured, and stealth-ready.

🧪 1. Burp Suite (Web attack proxy)
🔍 Intercepts and modifies web traffic
Setup:

Set browser to use Burp’s proxy (127.0.0.1:8080)

Import Burp’s SSL cert into your browser to avoid HTTPS issues

🌐 2. Wireshark (Packet sniffer)
📡 Capture and analyze network packet
🧠 Useful for: MITM, DNS leaks, ARP spoofing evidence
sudo usermod -aG wireshark $USER
Restart or log out to apply group permissions

📡 3. Nmap (Port scanner / Network mapper)
Scan a network:
nmap -sS -Pn 192.168.1.0/24
Aggressive scan with OS detection:
nmap -A target.com

🥷 4. proxychains + VPN + Tor
🧩 Layered anonymization
Route traffic through:
VPN → proxychains → Tor → target

➤ Install:
sudo apt install proxychains tor

➤ Edit /etc/proxychains.conf and ensure:
dynamic_chain
proxy_dns
tcp_read_time_out 15000
tcp_connect_time_out 8000
[ProxyList]
socks5 127.0.0.1 9050

➤ Start Tor:
sudo systemctl start tor

➤ Run tools anonymously:
proxychains nmap -sT target.com


📌 spiderfoot -l 0.0.0.0:5001
📌 exiftool image.jpg
📌 recon-ng > marketplace install all
📌 intitle:"index of" + "backup.zip"
📌 site:pastebin.com "email"
📌 Use ProtonMail + AI face + VPN for fake personas


🌀 5. MAC Spoofing
To fake your network identity.
sudo apt install macchanger
sudo ip link set wlan0 down
sudo macchanger -r wlan0
sudo ip link set wlan0 up



| Command              | Purpose                              |
| -------------------- | ------------------------------------ |
| `pwd`                | Show current directory               |
| `ls -l`              | List files with detailed permissions |
| `chmod 600 filename` | Owner read/write, no one else access |
| `chmod 700 dirname`  | Owner full access (rwx), no one else |
| `useradd username`   | Add a new user                       |
| `passwd username`    | Set/change user password             |
| `su username`        | Switch user                          |
| `mkdir dirname`      | Create directory                     |
| `cd dirname`         | Change directory                     |



| **Purpose**               | **Command**                                 |
| ------------------------- | ------------------------------------------- |
| List users                | `net user`                                  |
| See groups                | `net localgroup`                            |
| See who is admin          | `net localgroup Administrators`             |
| Add user to admin         | `net localgroup Administrators <user> /add` |
| Create new user           | `net user newuser password /add`            |
| Change directory          | `cd`                                        |
| List directory            | `dir`                                       |
| See environment variables | `set`                                       |
| Open Task Manager         | `taskmgr`                                   |
| See running tasks         | `tasklist`                                  |
| Check current user        | `whoami`                                    |
| Get system info           | `systeminfo`                                |
| Run command as admin      | `runas /user:Administrator cmd`             |


# View all user accounts
net user

# View group memberships
net localgroup

# Add user to administrators group
net localgroup Administrators username /add

# View scheduled tasks
schtasks /query /fo LIST /v

# Create new user
net user winshadow P@ssword123 /add

# Check current user
whoami

# Run as administrator
runas /user:Administrator cmd

# Find files with sensitive info
dir /s *pass*  # (Look for creds)

