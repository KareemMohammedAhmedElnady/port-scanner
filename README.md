# 🔍 Simple Port Scanner

A lightweight Python-based port scanner that detects open ports on a target host and identifies running services using multi-threading for fast results.

---

## 📌 Features

- ✅ Scans any IP address or domain name
- ✅ Identifies common services (HTTP, SSH, FTP, RDP...)
- ✅ Multi-threaded scanning (100x faster than sequential)
- ✅ Custom port range support
- ✅ Clean summary report of all open ports

---

## 🚀 Demo

```
  Enter target (IP or domain): scanme.nmap.org
  Start port [default: 1]:
  End port   [default: 1024]:

=======================================================
          🔍 SIMPLE PORT SCANNER
=======================================================
  Target   : scanme.nmap.org (45.33.32.156)
  Range    : Port 1 → 1024
  Started  : 2024-01-15 14:32:10
=======================================================

  Scanning...

  [+] Port 22     OPEN   →  SSH
  [+] Port 80     OPEN   →  HTTP

=======================================================
  ✅ Scan Complete!
  Found 2 open port(s) out of 1024 scanned.

  📋 Summary of Open Ports:
  -----------------------------------
  Port 22     →  SSH
  Port 80     →  HTTP
=======================================================
```

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| `socket` | Network connections |
| `threading` | Parallel scanning |
| `datetime` | Scan timestamps |

---

## ⚙️ How to Run

**1. Clone the repository:**
```bash
git clone https://github.com/KareemMohammedAhmedElnady/port-scanner.git
cd port-scanner
```

**2. Run the scanner:**
```bash
python port_scanner.py
```

> No external libraries needed — uses Python standard library only.

---

## ⚠️ Legal Disclaimer

This tool is intended for **educational purposes only**.  
Only scan systems you **own** or have **explicit permission** to test.  
Unauthorized port scanning may be illegal in your jurisdiction.

---

## 👨‍💻 Author

**Kareem Mohamed Elnady**  
Communications & Computer Engineering Student  
🔗 [LinkedIn](https://www.linkedin.com/in/kareem-elnady-23bb9a252)  
📧 kareemelnady512@gmail.com

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
