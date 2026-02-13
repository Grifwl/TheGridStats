# TheGridStats

🌐 [Català](README.ca.md) | [Castellano](README.es.md)

Tool to calculate [Ingress](https://ingress.com) statistics variation between two dates, using the [The Grid](https://the-grid.org) API.

Given a date range, the program retrieves all statistics uploads for the period, takes the first and the last, and shows the difference for every statistic that has changed.

---

## Requirements

- Python 3.9 or higher
- Account at [The Grid](https://the-grid.org)
- The Grid API key (see next section)

---

## Getting the API key

1. Go to [https://the-grid.org/settings](https://the-grid.org/settings)
2. Find the **DATA EXPORT** section
3. Copy your API key

---

## Setting up the `.env` file

At the project root, create a file named `.env` with the following content:

```
API_KEY=your-api-key-here
API_BASE_URL=https://the-grid.org/r/export/
TIMEZONE=Europe/London
```

Replace `your-api-key-here` with the key obtained from The Grid.

`TIMEZONE` must be a valid [IANA timezone name](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). Some examples:

| Timezone | IANA name |
|----------|-----------|
| Spain, France, Italy | `Europe/Madrid` |
| Portugal, UK (winter) | `Europe/Lisbon` |
| UK | `Europe/London` |
| USA East | `America/New_York` |
| USA West | `America/Los_Angeles` |

If `TIMEZONE` is not set or is invalid, the program will try to use the system timezone. If that also fails, it will fall back to UTC.

> ⚠️ **Important:** This file contains your private key. Never share it or push it to any repository.

---

## Installation and execution

### Windows (PowerShell)

**1. Install Python 3**

Download the official installer from [https://www.python.org/downloads](https://www.python.org/downloads) and run it.

> ⚠️ **Important:** During installation, check the **"Add Python to PATH"** option before clicking Install.

Verify the installation:
```powershell
python --version
```

**2. Install Git**

Download the official installer from [https://git-scm.com/download/win](https://git-scm.com/download/win) and run it with default options.

Verify the installation:
```powershell
git --version
```

**3. Clone the project**
```powershell
git clone https://github.com/Grifwl/TheGridStats.git
cd TheGridStats
```

**4. Create the virtual environment**
```powershell
python -m venv .venv
```

**5. Activate the virtual environment**
```powershell
.venv\Scripts\Activate.ps1
```

> If you get a permissions error, run this first:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

**6. Install dependencies**
```powershell
pip install -r requirements.txt
```

**7. Create the `.env` file** (see previous section)

**8. Run the program**
```powershell
python main.py
```

---

### Linux / WSL (Bash)

**1. Install Python 3 if not already installed**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

Verify the installation:
```bash
python3 --version
```

**2. Install Git if not already installed**
```bash
sudo apt install git
```

Verify the installation:
```bash
git --version
```

**3. Clone the project**
```bash
git clone https://github.com/Grifwl/TheGridStats.git
cd TheGridStats
```

**4. Create the virtual environment**
```bash
python3 -m venv .venv
```

**5. Activate the virtual environment**
```bash
source .venv/bin/activate
```

**6. Install dependencies**
```bash
pip install -r requirements.txt
```

**7. Create the `.env` file** (see previous section)

**8. Run the program**
```bash
python3 main.py
```

---

## Usage

When running the program, it will ask for the start and end dates of the period:

```
Date format: YYYY-MM-DD or YYYY-MM-DD HH:MM
Examples: '2026-02-07' or '2026-02-13 08:00'

Start date: 2026-02-07
End date:   2026-02-13
```

Dates are entered in **local time (CET/CEST)**.

If no time is specified:
- Start date defaults to **00:00**
- End date defaults to **23:59**

The program will show the variation of all statistics that have changed in the period:

```
Period: 2026-02-07 00:00:00+01:00 → 2026-02-13 23:59:59+01:00
Initial statistics: 2026-02-07 08:12:45+01:00
Final statistics:   2026-02-13 07:52:30+01:00

Changes:
  ap: +24479
  lifetime_ap: +24479
  hacks: +29
  drone_hacks: +29
  ...
```

---

## Project structure

```
TheGridStats/
├── domain/                  # Business logic
│   ├── models/
│   │   └── statistics/
│   │       ├── statistics.py
│   │       ├── statistics_history.py
│   │       └── statistics_difference.py
│   └── ports/
│       └── statistics_repository.py
├── application/             # Use cases
│   └── use_cases/
│       └── calculate_statistics_difference.py
├── infrastructure/          # API communication
│   ├── adapters/
│   │   └── game_api_statistics_adapter.py
│   └── mappers/
│       └── api_statistics_mapper.py
├── tests/                   # Automated tests
├── main.py                  # Entry point
├── requirements.txt         # Dependencies
├── .env                     # API key (not included in repository)
└── .gitignore
```

---

## Dependencies

| Package | Minimum version | Usage |
|---------|-----------------|-------|
| requests | 2.31.0 | API calls |
| python-dotenv | 1.0.0 | `.env` file reading |
| tzdata | 2024.1 | Time zones on Windows |

---

## License

Personal open source project. You are free to use, modify and share it.