# AI-Powered Student Data Cleaning Workflow (n8n)

## Overview

This project is an end-to-end **AI-powered data cleaning workflow**
built with **n8n**. It automatically downloads a CSV file from Google
Drive, validates and standardizes student records using an LLM,
separates valid and rejected records, and uploads the resulting CSV
files back to Google Drive.

## Workflow

``` text
Manual Trigger
      │
      ▼
Download CSV (Google Drive)
      │
      ▼
Extract From File (CSV)
      │
      ▼
Basic LLM Chain
      │
      ▼
Code (JavaScript)
      │
      ▼
IF
├─────────────────────┐
│                     │
▼                     ▼
Valid Records     Rejected Records
│                     │
▼                     ▼
Convert to CSV    Convert to CSV
│                     │
▼                     ▼
Upload to Drive   Upload to Drive
```

## Features

-   Downloads CSV files from Google Drive
-   Uses AI to validate and normalize records
-   Detects invalid email addresses
-   Standardizes names, courses, dates, and boolean values
-   Separates valid and rejected records
-   Generates two output CSV files
-   Uploads processed files back to Google Drive

## Technologies

-   n8n
-   OpenAI Chat Model
-   Google Drive
-   JavaScript (Code Node)

## Validation Rules

The AI validates and normalizes fields such as:

-   Student ID
-   Name
-   Email
-   Phone Number
-   Course
-   Fee Paid
-   City
-   Enrolled Date

Examples: - Invalid email → `INVALID_EMAIL` - Missing phone →
`MISSING` - Unknown city → `UNKNOWN` - Date converted to `YYYY-MM-DD` -
Fee Paid converted to `true` / `false`

## Output Files

### Clean_students.csv

Contains records that passed validation.

### Rejected_students.csv

Contains records requiring manual review or correction.

## How to Run

1.  Upload the source CSV to Google Drive.
2.  Execute the workflow in n8n.
3.  The workflow validates and cleans each record.
4.  Two CSV files are generated:
    -   Clean_students.csv
    -   Rejected_students.csv
5.  Both files are uploaded to Google Drive.

## Future Enhancements

-   Email notification with processed files
-   Slack or Microsoft Teams notifications
-   AI-generated data quality report
-   Scheduled execution
-   Webhook/API trigger
-   Database integration
-   Human approval workflow

## Author

**Arshad Ahamed**

Built as a learning project to demonstrate AI-powered workflow
automation using n8n and OpenAI.
