# Day 12: Log File Analyzer

## Project Description
This project provides a Python-based command-line tool for parsing and analyzing server log files. It can identify common patterns such as log level distribution, frequently occurring messages, HTTP status code distribution, and top IP addresses. It also includes a basic anomaly detection feature to identify spikes in error messages.

## Features
- **Log Parsing**: Supports simple log formats (e.g., `[TIMESTAMP] [LEVEL] MESSAGE`) and Apache Common Log Format.
- **Log Level Distribution**: Counts occurrences of different log levels (e.g., INFO, WARNING, ERROR).
- **Top Messages**: Identifies the most frequent log messages.
- **HTTP Status Code Analysis**: For Apache logs, analyzes the distribution of HTTP status codes (e.g., 200, 404, 500).
- **Top IP Addresses**: For Apache logs, identifies the most frequent client IP addresses.
- **Error Spike Detection**: Detects periods with an unusually high number of error messages within a defined time window.

## How to Use

### Prerequisites
- Python 3.x

### Installation
No special installation is required beyond having Python installed. Simply clone the repository:

```bash
git clone https://github.com/Haris-Ahmed83/30-day-python-projects.git
cd 30-day-python-projects/Day_12_Log_File_Analyzer
```

### Running the Analyzer
To run the log file analyzer, execute the `log_analyzer.py` script with the path to your log file:

```bash
python3 log_analyzer.py <path_to_your_log_file>
```

**Example with a simple log file:**

First, create a sample log file (e.g., `sample_simple.log`):

```
[2026-03-06 10:00:01] [INFO] User 'john_doe' logged in successfully.
[2026-03-06 10:00:05] [WARNING] Deprecated API call detected in module 'auth'.
[2026-03-06 10:00:10] [INFO] Data processed for report 'monthly_sales'.
[2026-03-06 10:00:12] [ERROR] Database connection failed: Timeout.
[2026-03-06 10:00:15] [INFO] User 'jane_smith' logged out.
[2026-03-06 10:00:18] [ERROR] Database connection failed: Timeout.
[2026-03-06 10:00:20] [ERROR] Database connection failed: Timeout.
[2026-03-06 10:00:21] [ERROR] Database connection failed: Timeout.
[2026-03-06 10:00:22] [ERROR] Database connection failed: Timeout.
[2026-03-06 10:00:25] [INFO] Application shutdown initiated.
```

Then run the analyzer:

```bash
python3 log_analyzer.py sample_simple.log
```

**Example with an Apache-like log file:**

First, create a sample log file (e.g., `sample_apache.log`):

```
192.168.1.1 - - [06/Mar/2026:10:05:03 +0000] "GET /index.html HTTP/1.1" 200 1024
192.168.1.2 - - [06/Mar/2026:10:05:10 +0000] "POST /api/data HTTP/1.1" 201 50
192.168.1.1 - - [06/Mar/2026:10:05:15 +0000] "GET /images/logo.png HTTP/1.1" 200 512
192.168.1.3 - - [06/Mar/2026:10:05:20 +0000] "GET /nonexistent HTTP/1.1" 404 250
192.168.1.1 - - [06/Mar/2026:10:05:25 +0000] "GET /index.html HTTP/1.1" 200 1024
192.168.1.4 - - [06/Mar/2026:10:05:30 +0000] "GET /admin HTTP/1.1" 401 120
```

Then run the analyzer:

```bash
python3 log_analyzer.py sample_apache.log
```

## Project Structure

```
.gitignore
README.md
Day_12_Log_File_Analyzer/
├── log_analyzer.py
└── README.md
```

## Contributing
Feel free to fork the repository, open issues, or submit pull requests. All contributions are welcome!
