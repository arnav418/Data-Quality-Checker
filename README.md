# 🚀 Automated Data Quality Checker

## 📌 Overview

This project is a rule-based **Data Quality Validation System** that checks datasets for errors such as null values, duplicates, and constraint violations.

It generates Excel reports, logs issues into a MySQL database, and supports automated execution using a scheduler.

---

## 🧩 Architecture

CSV Data → Validation Rules (JSON) → Error Detection → Excel Report → MySQL Logging → Scheduler

---

## ⚙️ Tech Stack

- **Python** (Pandas, PyMySQL, OpenPyXL, Schedule)
- **MySQL** (Audit logging)
- **Excel Automation** (Reporting)
- **JSON** (Configurable validation rules)

---

## 🔥 Features

- ✅ Null value detection
- ✅ Duplicate detection
- ✅ Rule-based validation (min/max constraints)
- ✅ JSON-configurable rules (no code change required)
- ✅ Color-coded Excel reports
- ✅ SQL audit logging with timestamps
- ✅ Automated scheduling

---

## 📂 Project Structure

```
data-quality-checker/
│
├── data/
│   └── sample_data.csv
│
├── config/
│   └── rules.json
│
├── scripts/
│   ├── validator.py
│   ├── report_generator.py
│   ├── db_logger.py
│   ├── scheduler.py
│   └── main.py
│
├── reports/
├── requirements.txt
└── README.md
```

---

## 🛠️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/your-username/data-quality-checker.git
cd data-quality-checker
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup MySQL

```sql
CREATE DATABASE data_quality_db;

USE data_quality_db;

CREATE TABLE audit_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    issue TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 4. Run Validation

```bash
python scripts/main.py
```

### 5. Run Automation

```bash
python scripts/scheduler.py
```

---

## 📊 Output

- Excel report with detected issues
- MySQL audit log table with timestamps

---

## 🧠 Key Learnings

- Built configurable validation systems using JSON
- Implemented automated reporting pipelines
- Integrated Python with MySQL for audit logging
- Developed scheduled data quality monitoring system

---

## 🚀 Future Improvements

- Add outlier detection (IQR/Z-score)
- Build dashboard for monitoring issues
- Deploy on cloud

---

## 👨‍💻 Author

**Arnav Priyadarshi**
