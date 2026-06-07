# automated-outreach-pipeline
# Automated Outreach Pipeline 🚀

An automated, asynchronous B2B lead generation and cold outbound engine. This system connects directly to the **Apollo API** to extract highly targeted prospect lists, filters leads according to custom logic, compiles hyper-personalized messages via dynamic email layouts, and sequences delivery using the **Resend API**.

## 🏗️ Project Architecture

The pipeline consists of modular micro-services designed for clean division of labor:

*   **`main.py`** — The central engine orchestrating runtime execution, data piping, loops, and error-handling.
*   **`apollo_service.py`** — Handles querying, data-scraping, filtering, pagination, and data-normalization from the Apollo target parameters.
*   **`resend_service.py`** — Manages transactional outbound traffic, connection handshakes, rate limiting, and API execution handling via Resend.
*   **`email_template.py`** — Houses semantic HTML/CSS design blueprints and placeholders for dynamic text injection.

---

## 🛠️ Tech Stack & Prerequisites

*   **Runtime Environment:** Python 3.10+
*   **Lead Intelligence Provider:** [Apollo.io API](https://apollo.io)
*   **Delivery Gateway:** [Resend API](https://resend.com)
*   **Core Libraries:** `requests`, `python-dotenv`

---

## ⚙️ Setup & Configuration

### 1. Environment Configurations
Create a `.env` file in the root directory of your project folder to safely inject production API keys (ensure this file is blocked by your `.gitignore`):

```env
APOLLO_API_KEY=your_apollo_api_key_here
RESEND_API_KEY=re_your_resend_api_key_here
SENDER_EMAIL=your-verified-domain@yourcompany.com
```

### 2. Dependency Installation
Install the necessary package requirements:
```bash
pip install requests python-dotenv
```

---

## 🚀 Execution Guide

Run the primary automation file to trigger the target scraping and outbound delivery flow:
```bash
python main.py
```

### Automation Sequence:
1.  **Extraction:** `apollo_service.py` pings Apollo to search for records based on location, title, or industry filters.
2.  **Compilation:** `email_template.py` processes the resulting list, generating targeted messaging fields for each recipient.
3.  **Delivery:** `resend_service.py` formats the transactional API payload and dispatches the customized copy.

---

## 🔒 Security Best Practices
*   **`.gitignore` Compliance:** Never commit your `.env` configuration file containing active credentials to GitHub.
*   **Rate Limits:** Built-in safeguards comply with API execution thresholds for both Apollo and Resend packages to protect domain health.
