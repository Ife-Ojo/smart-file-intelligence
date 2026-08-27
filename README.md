# Smart File Intelligence

> A Python CLI that recursively analyzes directories to detect duplicate files, uncover storage patterns, and quantify recoverable space.

Built with Python, `pathlib`, SHA-256 hashing, and Rich, Smart File Intelligence combines filesystem analysis, data aggregation, duplicate detection, and structured reporting into a modular command-line application.

## Overview

Large directories can quickly become difficult to manage. Files accumulate, duplicate copies consume storage, and it can be difficult to identify where space is actually being used.

Smart File Intelligence automates this analysis by scanning a directory recursively and turning raw filesystem data into actionable insights about storage usage, file types, duplicates, large files, and file age.

### Example Analysis

A scan of a 310-file Downloads directory produced:

| Metric                      |    Result |
| --------------------------- | --------: |
| Files scanned               |       310 |
| Total storage               |   2.05 GB |
| Average file size           |   6.77 MB |
| Most common file type       |    `.pdf` |
| Duplicate files             |        73 |
| Duplicate groups            |        33 |
| Potential duplicate savings | 141.92 MB |
| Storage recovery potential  |      6.8% |

The application identified **141.92 MB of potentially recoverable storage** from duplicate files alone.

## Key Features

* Recursive directory scanning
* File and storage statistics
* File-type distribution analysis
* Storage usage by file extension
* Duplicate detection using SHA-256
* Duplicate storage savings calculation
* Storage recovery percentage
* Largest-file analysis
* File age analysis
* Interactive CLI
* JSON report generation
* Configurable analysis options
* Defensive filesystem error handling

## How It Works

The application follows a modular analysis pipeline:

```text
Directory
    ↓
Recursive file discovery
    ↓
File statistics
    ↓
Extension analysis
    ↓
Duplicate candidate filtering
    ↓
SHA-256 content comparison
    ↓
Analytics & insights
    ↓
Terminal presentation
    ↓
Optional JSON report
```

### Duplicate Detection

Duplicate detection uses a two-stage approach.

First, files are grouped by size. Files with different sizes cannot contain identical content, so they can immediately be excluded from hashing.

Only files sharing the same size are then hashed using SHA-256.

```text
All files
    ↓
Group by size
    ↓
Same-size candidates
    ↓
SHA-256 hashing
    ↓
Identical content
    ↓
Duplicate groups
```

This reduces unnecessary file reads compared with hashing every file in the directory.

The application also calculates how much storage could potentially be recovered by removing duplicate copies.

## CLI

The interactive interface provides access to individual analysis areas:

```text
1. Full analysis
2. Storage
3. File types
4. Duplicates
5. Largest files
6. Old files
7. Generate report
8. Exit
```

Run the application by providing a directory:

```powershell
python -m smart_file_intelligence "C:\Users\YourName\Downloads"
```

The number of largest files displayed can be configured:

```powershell
python -m smart_file_intelligence "C:\Users\YourName\Downloads" --largest 10
```

Reports can also be generated directly from the command line:

```powershell
python -m smart_file_intelligence "C:\Users\YourName\Downloads" --report
```

A custom report path can be specified:

```powershell
python -m smart_file_intelligence "C:\Users\YourName\Downloads" --report --report-path results/report.json
```

## JSON Reporting

The application can export analysis results as a structured JSON report.

Reports contain key information from the scan, including:

* File counts
* Storage statistics
* File-type information
* Largest files
* Old files
* Duplicate groups
* Duplicate storage savings
* Analytical metrics

This allows the results to be consumed outside the interactive terminal interface.

## Module Responsibilities

| Module          | Responsibility                                       |
| --------------- | ---------------------------------------------------- |
| `__main__.py`   | Application entry point and CLI arguments            |
| `analyzer.py`   | File discovery and filesystem analysis               |
| `analytics.py`  | Derived statistics and storage insights              |
| `duplicates.py` | Duplicate candidate filtering and SHA-256 comparison |
| `display.py`    | Terminal tables, panels, and visualisations          |
| `menu.py`       | Interactive CLI menu                                 |
| `reporter.py`   | JSON report generation                               |
| `utils.py`      | Shared formatting utilities                          |

## Engineering Highlights

This project demonstrates practical Python development across several areas:

* Modular application architecture
* Filesystem traversal with `pathlib`
* Command-line interfaces with `argparse`
* SHA-256 content hashing
* Data aggregation using dictionaries and collections
* Defensive filesystem error handling
* Separation of analysis, analytics, presentation, and reporting
* Structured JSON output
* Performance-conscious duplicate detection

## Technologies

* `Python`  — 3.14
* `pathlib` — filesystem operations
* `hashlib` — SHA-256 hashing
* `argparse` — command-line arguments
* `datetime` — file age analysis
* `json` — structured report generation
* `collections` — data grouping
* `Rich` — terminal formatting and visualisation

## Installation

Clone the repository:

```bash
git clone https://github.com/Ife-Ojo/smart-file-intelligence.git
cd smart-file-intelligence
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependency:

```bash
pip install rich
```

## Screenshots

<div>

<img src="https://github.com/user-attachments/assets/c5617968-04dd-4452-9c39-a51d4e76a088" width="350" height="340" alt="Main menu">&nbsp;&nbsp;&nbsp;<img src="https://github.com/user-attachments/assets/c9b5c5ab-7989-40cb-9e29-6ca33349cb3d" width="350" height="340" alt="Storage analysis">

<br><br>

<img src="https://github.com/user-attachments/assets/5760ac01-7382-4e77-8e6d-9771ffac356f" width="450" height="200" alt="Largest files">&nbsp;&nbsp;&nbsp;<img src="https://github.com/user-attachments/assets/7aba4ecd-9525-40f7-a5d9-1f89c17170e4" width="450" height="200" alt="Old files">

<br><br>

<img src="https://github.com/user-attachments/assets/6f9c5f8c-2d70-447f-a4be-17a52dd4ad15" width="300" alt="Duplicate detection">

</div>
