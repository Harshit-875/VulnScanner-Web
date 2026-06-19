# 🛡️ VulnScanner - Web Vulnerability Scanner

A full-stack web application that automatically detects common web vulnerabilities such as **SQL Injection (SQLi)** and **Cross-Site Scripting (XSS)** in web applications.

Built using **Python**, **Flask**, and **BeautifulSoup**, this project demonstrates practical knowledge of web security testing, crawling, payload injection, and vulnerability detection.

---

# 🚀 Features

* 🌐 Web-based UI using Flask
* 🔍 Crawls internal pages automatically
* 🧪 Detects:

  * SQL Injection (SQLi)
  * Cross-Site Scripting (XSS)
* 📡 Real-time scan logs
* 🕷️ Form discovery and payload injection
* ⚡ Fast scanning using Requests library
* 🎨 Dark-themed hacker-style interface
* 🧠 Beginner-friendly architecture for cybersecurity learning

---

# 🧰 Tech Stack

## Backend

* Python
* Flask
* Requests
* BeautifulSoup4
* urllib3

## Frontend

* HTML5
* CSS3
* Vanilla JavaScript

---

# 📁 Project Structure

```bash
VulnScanner-Web/
│
├── app.py
├── scanner_logic.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/VulnScanner-Web.git
cd VulnScanner-Web
```

---

## 2️⃣ Create Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and visit:

```bash
http://127.0.0.1:5000
```

---

# 📦 requirements.txt

```txt
flask
requests
beautifulsoup4
urllib3
```

---

# 🔍 How It Works

1. User enters a target URL.
2. The scanner crawls internal pages.
3. All forms and input fields are discovered.
4. SQLi and XSS payloads are injected.
5. Responses are analyzed for:

   * Database error messages
   * Reflected scripts
   * Suspicious behavior
6. Results are displayed in real-time on the dashboard.

---

# 🧪 Example Payloads Used

## SQL Injection

```sql
' OR '1'='1
" OR "1"="1
admin' --
```

## XSS

```html
<script>alert('XSS')</script>
<img src=x onerror=alert(1)>
```

---

# 📸 Future Improvements

* Authentication testing
* CSRF detection
* Multi-threaded crawling
* Report generation (PDF/HTML)
* Burp Suite integration
* Login brute-force module
* AI-based vulnerability classification

---

# ⚠️ Disclaimer

This project is intended for:

* Educational purposes
* Security research
* Authorized penetration testing only

❌ Do NOT use this tool on websites without explicit permission.

The developer is not responsible for misuse or illegal activities.

---

# 📚 Learning Outcomes

This project demonstrates understanding of:

* Web Application Security
* HTTP Requests & Responses
* HTML Parsing
* Vulnerability Assessment
* Flask Web Development
* Automation using Python
* Cybersecurity Fundamentals

---

# 👨‍💻 Author

## Harshit Gupta

* B.Tech CSE (Cybersecurity)
* Python & Web Security Enthusiast
* Ethical Hacking Learner
* Content Creator at CyberWalk Hindi

---

# 🌟 Support

If you like this project:

⭐ Star the repository
🍴 Fork the project
📢 Share with others

---

# 📄 License

This project is licensed under the MIT License.
