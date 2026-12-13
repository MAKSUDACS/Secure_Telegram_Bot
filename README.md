# Secure Telegram Bot Microservice

A secure asynchronous Telegram bot microservice built with Python and `python-telegram-bot`.

## Features

- **Role-Based Access Control (RBAC):** Restricts bot commands to whitelisted Telegram Admin IDs.
- **Security Audit Logging:** Records unauthorized access attempts with user ID, username, attempted command, and timestamp.
- **Inline Menu:** Provides an interactive Telegram menu.
- **System Monitoring:** Displays CPU, RAM, and Disk usage.
- **Async Pipeline:** Runs a demonstration processing pipeline asynchronously.
- **Concurrency Protection:** Uses `asyncio.Lock` to prevent overlapping pipeline executions.
- **CSV Report:** Generates and delivers a CSV report through Telegram.
- **SHA-256 Receipt:** Generates a SHA-256 checksum for the report.
- **Error Handling:** Handles pipeline and application errors.

## Project Structure

```text
Secure_Telegram_Bot/
├── bot/
│   ├── __init__.py
│   ├── auth.py
│   └── bot_controller.py
├── core/
│   ├── __init__.py
│   ├── pipeline.py
│   └── system_monitor.py
├── data/
├── logs/
├── reports/
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- Telegram Bot Token
- Telegram Admin User ID

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Secure_Telegram_Bot
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root using `.env.example` as a template.

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
WHITELISTED_ADMINS=your_telegram_user_id
```

Never publish your real `.env` file or Telegram Bot Token.

## Run the Bot

```bash
python main.py
```

## Telegram Commands

| Command | Description |
|---|---|
| `/start` | Opens the admin menu |
| `/sysinfo` | Displays system information |
| `/run_pipeline` | Runs the processing pipeline and sends a CSV report |

## Security

- Only whitelisted Telegram IDs can access protected commands.
- Unauthorized requests receive `403 Forbidden: Access Denied`.
- Unauthorized access attempts are recorded in `logs/security_audit.log`.
- Environment secrets are excluded from Git using `.gitignore`.

## Pipeline Report

The demonstration pipeline creates a CSV report containing sample records and provides:

- Total record count
- Execution duration
- Quarantined record count
- SHA-256 checksum

## Author

**Maksuda**

## Disclaimer

This project uses sample demonstration records and is intended for educational purposes.
