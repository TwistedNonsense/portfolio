# Email Automation & Data Extraction System

## Overview

A fully automated system that processes incoming emails, extracts structured data, and stores it in a clean, organized format for business use.

Built using **Google Apps Script** and **Google Sheets**, this solution eliminates manual data entry by turning unstructured email content into actionable, structured records.

**Scroll to the bottom to see screenshots!**

---

## The Problem

Many businesses receive critical information through email:

* Website contact form submissions
* Quote requests
* Service inquiries
* Order or lead notifications

This data is often:

* Buried in inboxes
* Inconsistently formatted
* Manually copied into spreadsheets or CRMs

This leads to _wasted time, missed opportunities, and human error_.

---

## The Solution

This system automatically:

1. Detects incoming emails based on predefined rules
2. Extracts key data points (name, email, phone, request details, etc.)
3. Normalizes and structures the data
4. Stores it in a centralized Google Sheet
5. Tracks processing status and errors

The result is a reliable, hands-off pipeline from **email → structured data → business workflow**.

---

## Example Workflow

1. A customer submits a form or sends an inquiry email
2. Gmail automatically labels the message
3. The script processes the email in scheduled intervals
4. Relevant fields are extracted using configurable rules
5. A new structured record is created in Google Sheets
6. The email is marked as processed (or flagged if an error occurs)

---

## Key Features

* Automated email parsing and data extraction
* Configurable extraction rules (no code changes required for most updates)
* Duplicate detection to prevent repeated entries
* Error handling with logging for troubleshooting
* Scalable batch processing (handles multiple emails per run)
* Modular design for rapid deployment across different clients

---

## Example Use Cases

* Lead capture from website contact forms
* Service request intake and tracking
* Quote request processing
* Order or notification parsing from vendors
* General inbox automation and organization

---

## Screenshots

*(Add screenshots showing: incoming email → processed data in Google Sheets → logs/status tracking)*

---

## Tech Stack

* Google Apps Script
* Gmail API (via Apps Script)
* Google Sheets

---

## Outcome

This system reduces manual data entry, improves data accuracy, and ensures that important information is captured and acted on immediately.

In short: it turns messy inbox workflows into clean, reliable data pipelines.

## Screenshots

This is an example of some inbound emails located in the Gmail inbox. One is an example from a website contact form, another is an example of a common consumer inquiry, and the third is an example of an "unhelpful" consumer inquiry that doesn't provide much useful information.
![](https://github.com/Gambone-Automation/portfolio/blob/main/Email-Automation/Gmail-Inbox.png)

This screenshot shows the Google Sheet that the emails are processed into. The sheet is organized by columns that correspond to the extracted data from the emails.
![](https://github.com/Gambone-Automation/portfolio/blob/main/Email-Automation/GSheets_Parsed.png)

This screenshot shows the Processing Log tab of the GSheets file, which tracks the status of each email processing attempt.
![](https://github.com/Gambone-Automation/portfolio/blob/main/Email-Automation/GSheets_ProcessingLog.png)

This screenshot shows the Apps Script editor where the email processing script is configured and managed.
![](https://github.com/Gambone-Automation/portfolio/blob/main/Email-Automation/AppsScript_processed.png)

This screenshot shows the Summary tab of the GSheets file, which provides a friendly overview of the processed emails and their status.
![](https://github.com/Gambone-Automation/portfolio/blob/main/Email-Automation/GSheets_Summary.png)

This screenshot shows the custom HTML modal that lets the user add, edit, or remove new fields for data extraction. 
![](https://github.com/Gambone-Automation/portfolio/blob/main/Email-Automation/modal_FieldManager.png)

This screenshot shows the custom HTML modal that lets the user configure the extraction rules for each field.
![](https://github.com/Gambone-Automation/portfolio/blob/main/Email-Automation/modal_ExtractionRulesEditor.png)
