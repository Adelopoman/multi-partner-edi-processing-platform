# Database Design

## Overview

The application uses SQLite to store EDI transactions, audit events, and transaction lifecycle information.

---

# Entity Relationship Overview

purchase_orders

|

+---- transaction_status

|

+---- audit_log

---

## Table: purchase_orders

Purpose:

Stores successfully processed purchase orders.

### Columns

| Column       | Data Type |
| ------------ | --------- |
| id           | INTEGER   |
| partner_name | TEXT      |
| po_number    | TEXT      |
| buyer        | TEXT      |
| quantity     | INTEGER   |
| price        | REAL      |
| sku          | TEXT      |

### Constraints

- Primary Key (id)
- Unique (po_number)

---

## Table: audit_log

Purpose:

Stores system audit events.

### Columns

| Column     | Data Type |
| ---------- | --------- |
| id         | INTEGER   |
| event      | TEXT      |
| event_date | DATETIME  |

---

## Table: transaction_status

Purpose:

Tracks processing lifecycle.

### Columns

| Column      | Data Type |
| ----------- | --------- |
| id          | INTEGER   |
| po_number   | TEXT      |
| status      | TEXT      |
| status_date | DATETIME  |

---

## Status Lifecycle

RECEIVED

↓

PARSED

↓

VALIDATED

↓

STORED

↓

ARCHIVED

Possible Alternate Flow:

RECEIVED

↓

PARSED

↓

FAILED

OR

RECEIVED

↓

PARSED

↓

DUPLICATE

---

## Sample Query

View All Purchase Orders

SELECT \*
FROM purchase_orders;

---

## Sample Query

View Audit History

SELECT \*
FROM audit_log
ORDER BY event_date DESC;

---

## Sample Query

View Transaction Status

SELECT \*
FROM transaction_status
ORDER BY status_date DESC;
