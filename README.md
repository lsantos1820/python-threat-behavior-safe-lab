# 🛡️ Python Threat Behavior Safe Lab  
### Cybersecurity Defensive Simulation Project

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Security](https://img.shields.io/badge/Cybersecurity-Blue%20Team-green)
![Project](https://img.shields.io/badge/Project-Simulation%20Lab-orange)
![Status](https://img.shields.io/badge/Status-Active-success)

---

## 📌 Overview

This project is a **safe and controlled cybersecurity lab** designed to simulate threat-like behaviors from a **defensive (Blue Team) perspective**.

Instead of implementing real malicious capabilities, this lab focuses on:

- Understanding how threat behaviors manifest
- Observing simulated artifacts
- Practicing incident analysis
- Reinforcing defensive strategies

🔒 **No harmful actions are performed. This project is 100% educational and safe.**

---

## 🎯 Objectives

- Simulate suspicious behaviors in a controlled environment  
- Understand how incidents leave traces (artifacts/logs)  
- Practice defensive thinking and incident response  
- Build a cybersecurity portfolio project aligned with ethical practices  
- Strengthen Python skills applied to security scenarios  

---

## 🏗️ Architecture

User Interaction
↓
main.py (menu)
↓
┌──────────────────────────────┐
│ Simulation Modules │
│ │
│ file_simulator.py │
│ input_monitor_demo.py │
│ ransom_note_demo.py │
└──────────────────────────────┘
↓
logger.py
↓
logs/simulation.log


---

## ⚙️ Features

### 📁 File Behavior Simulation
- Generates controlled file copies
- Demonstrates how data could be impacted during suspicious activity
- Preserves original files

---

### ⌨️ Local Input Monitoring (Safe)
- Captures only user input inside the application
- Demonstrates logging behavior
- No system-level key capture

---

### 📄 Incident Note Simulation
- Creates a simulated “incident message”
- Demonstrates social engineering tactics
- Helps understand attacker communication patterns

---

### 🧾 Logging System
- Records all simulated actions
- Provides traceability for analysis
- Mimics real-world incident logs

---

## 🔐 Security Considerations

This project was intentionally designed to **avoid any malicious behavior**.

It does NOT:

- Encrypt real user files  
- Capture global keystrokes  
- Establish persistence  
- Exfiltrate data  
- Operate stealthily  
- Bypass security mechanisms  

---

## 🧠 MITRE ATT&CK (Conceptual Mapping)

| Simulation Component | Related Concept |
|--------------------|----------------|
| File behavior simulation | Impact (Data Manipulation) |
| Input capture (local) | Credential Access (conceptual only) |
| Incident note | Social Engineering |
| Logging system | Detection & Response |

---

## 🛠️ Technologies Used

- Python 3.10+
- Standard Library (no external dependencies)
- File Handling
- Logging
- Modular Architecture

---

## ▶️ How to Run

```bash
git clone https://github.com/lsantos1820/python-threat-behavior-safe-lab.git
cd python-threat-behavior-safe-lab
python src/main.py

=== Threat Behavior Safe Lab ===
1 - File Simulation
2 - Input Capture
3 - Generate Incident Note
4 - Run All
0 - Exit

python-threat-behavior-safe-lab/
│
├── docs/
├── logs/
├── samples/
├── src/
│   ├── main.py
│   ├── file_simulator.py
│   ├── input_monitor_demo.py
│   ├── ransom_note_demo.py
│   └── logger.py
│
├── README.md
├── requirements.txt
└── .gitignore

🛡️ Defensive Insights

This lab reinforces key security practices:

Prevention
Least privilege
Regular updates
Endpoint protection
Secure backups
Detection
Monitor abnormal file activity
Analyze user behavior
Log suspicious actions
Response
Isolate affected systems
Preserve logs and evidence
Initiate incident response procedures
📚 Lessons Learned
Threat behavior can be studied safely without creating real risks
Logging is critical for incident investigation
User interaction is a common attack vector
Defensive mindset is essential in cybersecurity
Ethical boundaries must always be respected
🚀 Future Improvements
IOC simulation module
Log analysis dashboard
MITRE ATT&CK detailed mapping
Exportable incident reports
GUI interface (Tkinter)
Integration with SIEM concepts
👨‍💻 Author

Cybersecurity enthusiast focused on:

Cloud Security
Identity & Access Management
Threat Detection
Blue Team Operations
⚠️ Disclaimer

This project is strictly for educational purposes.

It does not contain real malware and must not be used for malicious activities.




