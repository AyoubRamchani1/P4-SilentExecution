[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1.3-black?logo=flask)](https://flask.palletsprojects.com/)
![Project](https://img.shields.io/badge/Project-Educational-success)


# Silent Execution Simulator

**Educational Cybersecurity Project | Python · Flask · HTML · CSS**

Silent Execution is an educational cybersecurity simulator designed to demonstrate selected behaviors associated with malicious software in a safe, controlled, and fictional environment.

The project includes a Python command-line application and a web-based dashboard built with Flask.

## Features

- **Browser Profile Simulation:** Display fictional credentials, cookies, and browsing history.
- **File Registry:** Manage fictional files and their availability status.
- **Blocking and Restoration:** Simulate file blocking and recovery.
- **Repeated Action Detection:** Handle repeated blocking attempts without changing the file state incorrectly.
- **Event Logging:** Record timestamps, actions, file identifiers, and results.
- **Web Dashboard:** Monitor simulations, file status, and event logs.
- **Calculator:** Perform basic arithmetic operations.

## Technologies

- Python
- Flask
- HTML5
- CSS3
- JSON
- Rich

## Project Structure

```text
P4-SilentExecution/
│
├── app.py
├── main.py
├── simulator.py
├── calculator.py
├── browser_profile.py
├── file_registry.py
├── event_logger.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── scenarios/
│   ├── scenario_1.json
│   └── scenario_2.json
│
├── templates/
│   └── index.html
│
└── logs/
    └── journal.txt
```

## Simulation Scenarios

### Scenario 1 — Complete Fictional Profile

- 2 credentials
- 3 cookies
- 2 browsing history entries
- **Total: 7 fictional elements**

### Scenario 2 — Profile Without Cookies

- 1 credential
- 0 cookies
- 1 browsing history entry
- **Total: 2 fictional elements**

## Installation

Clone the repository:

```bash
git clone https://github.com/AyoubRamchani1/P4-SilentExecution.git
cd P4-SilentExecution
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Web Application

Start the Flask application:

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

### Command-Line Application

Run the console version:

```bash
python main.py
```

## Validation and Tests

The project includes checks for:

- Basic calculator operations.
- Division by zero.
- Both fictional simulation scenarios.
- File blocking and restoration.
- Repeated blocking attempts.
- Event logging.
- Web dashboard functionality.

## Safety and Limitations

This project is strictly educational.

- Browser information is entirely fictional.
- File operations are simulated using an in-memory registry.
- The application does not access real browser profiles.
- The application does not encrypt, delete, or modify personal files.

The purpose is to understand selected cybersecurity concepts through a controlled simulation.

## Author

**Ayoub Ramchani**

GitHub: [AyoubRamchani1](https://github.com/AyoubRamchani1)


## Screenshots

### Security Operations Center Dashboard

![Dashboard Overview](screenshots/dashboard1.png)

### Event Logs, Calculator and Simulation Console

![Dashboard Details](screenshots/dashboard2.png)



## License

This project is provided for educational purposes.

## AI Assistance and External Tools

ChatGPT (OpenAI) was used as an AI-assisted development tool
to support code generation, code explanations, debugging,
and project documentation.

The project was implemented, integrated, and tested by the author.
All functionalities were tested in the local development environment.

