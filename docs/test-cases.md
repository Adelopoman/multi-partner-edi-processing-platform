# Test Cases

## Project

Multi-Partner EDI Processing Platform

---

## Test Case 001

### Title

Process Valid Purchase Order

### Input

ABC_PO850.edi

### Expected Result

- File processed successfully
- Record inserted into database
- Audit log generated
- Status updated to STORED
- File archived

Result:

PASS

---

## Test Case 002

### Title

Duplicate Purchase Order

### Input

Existing PO Number

### Expected Result

- Duplicate detected
- Database insert prevented
- Duplicate logged
- Status set to DUPLICATE

Result:

PASS

---

## Test Case 003

### Title

Missing PO Number

### Input

BEG Segment Missing

### Expected Result

- Validation failure
- Status FAILED
- Audit event generated

Result:

PASS

---

## Test Case 004

### Title

Invalid Quantity

### Input

PO1*1*ABC*EA*15.00\**VP*SKU100~

### Expected Result

- Quantity parsing error
- Status FAILED

Result:

PASS

---

## Test Case 005

### Title

Invalid Price

### Input

PO1*1*10*EA*ABC\**VP*SKU100~

### Expected Result

- Price parsing error
- Status FAILED

Result:

PASS

---

## Test Case 006

### Title

Archive Verification

### Input

Processed File

### Expected Result

File moved from:

inbound/

to

archive/

Result:

PASS
