# Mapping Specification

## Project

Multi-Partner EDI Processing Platform

---

## Overview

This document defines how incoming EDI 850 Purchase Order transactions are mapped to the internal database structure.

---

## Trading Partners

| Partner    | Identifier |
| ---------- | ---------- |
| ABC Retail | ABC        |
| XYZ Stores | XYZ        |
| MegaMart   | MEGA       |

---

## Transaction Type

ANSI X12 850 Purchase Order

---

## EDI Segment Mapping

### BEG Segment

Example:

BEG*00*SA\*ABC1001\*\*20240601~

| Element Position | Description           | Database Field |
| ---------------- | --------------------- | -------------- |
| BEG03            | Purchase Order Number | po_number      |
| BEG05            | Order Date            | order_date     |

---

### N1 Segment

Example:

N1*BY*ABC RETAIL~

| Element Position | Description | Database Field |
| ---------------- | ----------- | -------------- |
| N102             | Buyer Name  | buyer          |

---

### PO1 Segment

Example:

PO1*1*10*EA*15.00\**VP*SKU100~

| Element Position | Description       | Database Field |
| ---------------- | ----------------- | -------------- |
| PO102            | Quantity Ordered  | quantity       |
| PO104            | Unit Price        | price          |
| PO107            | Product Qualifier | qualifier      |
| PO108            | Product SKU       | sku            |

---

## Database Mapping

| Database Field | Source Segment |
| -------------- | -------------- |
| partner_name   | File Name      |
| po_number      | BEG03          |
| buyer          | N102           |
| quantity       | PO102          |
| price          | PO104          |
| sku            | PO108          |

---

## Validation Rules

### Purchase Order Number

Mandatory

Validation:

- Cannot be null
- Must be unique

---

### Quantity

Mandatory

Validation:

- Must be numeric
- Must be greater than zero

---

### Price

Mandatory

Validation:

- Must be numeric
- Must be greater than zero

---

### Buyer

Mandatory

Validation:

- Cannot be blank

---

## Error Handling

| Error             | Action             |
| ----------------- | ------------------ |
| Missing PO Number | Reject Transaction |
| Duplicate PO      | Log Duplicate      |
| Invalid Quantity  | Failed Status      |
| Invalid Price     | Failed Status      |
| File Read Error   | Audit Log Entry    |
