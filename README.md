# Multi-Partner EDI Processing Platform

## Project Overview

This project simulates a real-world Enterprise EDI (Electronic Data Interchange) processing platform capable of receiving, validating, processing, tracking, and archiving EDI Purchase Orders from multiple trading partners.

The solution demonstrates core EDI support and integration concepts commonly used in retail, manufacturing, logistics, healthcare, and supply-chain environments.

---

## Business Problem

Organizations receive thousands of EDI transactions daily from multiple trading partners.

Without automated validation and processing, organizations face:

- Duplicate orders
- Lost transactions
- Poor auditability
- Manual processing delays
- Compliance challenges

This platform addresses these issues through automated EDI processing.

---

## Features

### Trading Partner Identification

Automatically identifies incoming trading partners based on file naming conventions.

Supported partners:

- ABC Retail
- XYZ Stores
- MegaMart

---

### EDI 850 Purchase Order Processing

Parses the following EDI segments:

| Segment | Description              |
| ------- | ------------------------ |
| BEG     | Purchase Order Header    |
| N1      | Buyer Information        |
| PO1     | Purchase Order Line Item |

Extracted fields:

- Purchase Order Number
- Buyer Name
- Quantity
- Unit Price
- SKU

---

### Duplicate Detection

Prevents duplicate purchase orders from being stored.

Validation performed using:

- Purchase Order Number
- Database uniqueness checks

---

### Database Persistence

Stores processed purchase orders in SQLite.

Database tables:

- purchase_orders
- audit_log
- transaction_status

---

### Audit Logging

Captures operational events such as:

- File Received
- Partner Identified
- PO Parsed
- PO Stored
- Duplicate Detected
- File Archived

---

### Transaction Status Tracking

Tracks transaction lifecycle:

- PARSED
- VALIDATED
- STORED
- DUPLICATE
- FAILED
- ARCHIVED

---

### File Archiving

Successfully processed files are automatically moved to an archive folder.

Example:

Inbound:

ABC_PO850.edi

Archive:

ABC_PO850_20260623_120501.edi

---

## Technology Stack

- Python 3.x
- SQLite
- File System Processing
- EDI X12 Concepts
- Git
- GitHub

---

## Project Architecture

See:

docs/Architecture-Diagram.png

---

## Database Design

### purchase_orders

| Column       | Description           |
| ------------ | --------------------- |
| id           | Primary Key           |
| partner_name | Trading Partner       |
| po_number    | Purchase Order Number |
| buyer        | Buyer Name            |
| quantity     | Quantity              |
| price        | Unit Price            |
| sku          | Product SKU           |

---

### audit_log

| Column     | Description |
| ---------- | ----------- |
| id         | Primary Key |
| event      | Audit Event |
| event_date | Timestamp   |

---

### transaction_status

| Column      | Description           |
| ----------- | --------------------- |
| id          | Primary Key           |
| po_number   | Purchase Order Number |
| status      | Current Status        |
| status_date | Timestamp             |

---

## How to Run

### Clone Repository

git clone https://github.com/YOUR_USERNAME/edi-multi-partner-platform.git

### Navigate

cd edi-multi-partner-platform/scripts

### Create Database

python create_db.py

### Process Files

python process_all_updated.py

### View Orders

python view_orders.py

### View Audit Logs

python view_audit.py

### View Transaction Status

python view_status.py

---

## Sample Output

PURCHASE ORDER DETAILS

PO Number : ABC1001

Buyer : ABC RETAIL

Quantity : 10

Price : 15.00

SKU : SKU100

---

## Skills Demonstrated

This project demonstrates:

- EDI Fundamentals
- X12 Transaction Processing
- Purchase Order Automation
- Database Integration
- Duplicate Detection
- Audit Logging
- Transaction Lifecycle Management
- File Archiving
- Production Support Concepts
- Python Development
- SQL
- Git Version Control

---

## Future Enhancements

- 855 Purchase Order Acknowledgment
- 810 Invoice Processing
- 856 Advance Shipping Notice
- REST API Integration
- Dashboard Reporting
- Email Notifications
- Trading Partner Configuration UI

---

## Author

Adelopo Abdulazeez Oriyomi

EDI Analyst / Integration Engineer Portfolio Project
