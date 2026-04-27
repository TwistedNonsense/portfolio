# Automation & Integration Portfolio

## Overview
This repository contains a collection of real automation and integration tools & systems I've built that solve real business problems.

Each one demonstrates how manual, repetitive workflows can be transformed into reliable, automated systems using **Python**, **APIs**, **Google Workspace**, and other tools.

The focus is on building systems that:
- Reduce manual effort
- Improve data accuracy
- Create scalable, repeatable processes

---

## What This Portfolio Demonstrates
- End-to-end workflow automation  
- Email parsing and data extraction  
- API integrations and system connectivity  
- Data processing and transformation  
- Internal tools that improve operational efficiency  

---

## How to Navigate This Repository
Each project is contained in its own folder and includes:
- A dedicated README explaining the problem and solution  
- Screenshots or example inputs/outputs  
- Relevant (sanitized) source code  

Projects are designed to be reviewed quickly, with a focus on clarity and real-world applicability.

---

## Project Examples

### 🎱 APA Dues Tracker
A full-featured web application for managing American Poolplayers Association (APA) league operations, including dues tracking, team management, session automation, and financial reporting.

**Key Highlights:**
- Track weekly dues for all teams across divisions and sessions  
- Record payments with multiple methods (cash, check, digital, etc.)  
- Apply automatic credits (bye weeks, MVP awards)  
- Prevent duplicate payment entries  
- Maintain full payment history and audit trail  

📁 [`APA-Dues-Tracker/`](./APA-Dues-Tracker/)

---

### 🏋️‍♂️ Bout Builder
A comprehensive workflow engine for managing complex, real-world event logistics for youth wrestling leagues, including team management, event scheduling, match preparation, and venue coordination. 

**Key Highlights:**
- Multi-faceted system designed for use by multiple users with different roles and permissions
- Structured, scalable, user-focused, operationally effective

📁 [`BoutBuilder/`](./BoutBuilder/)

---

### 🤼‍♂️ Mat Assignments
A real-time event operations platform for managing wrestling tournaments, designed to provide live visibility, centralized control, and seamless coordination between event staff and attendees.

**Key Highlights:**
- A **live public interface** for attendees (no login required)
- A **centralized admin console** for tournament directors
- **Real-time synchronization** with upstream event data (Bout Builder)

The system is designed to operate reliably in fast-paced, high-noise environments where information must be instantly accessible and constantly updated.

📁 [`LiveMatAssignments/`](./LiveMatAssignments/)

---

### 📩 Email Automation & Data Extraction System
Transforms unstructured email content into structured, usable data automatically.

**Key Highlights:**
- Parses inbound emails using configurable extraction rules  
- Stores structured records in Google Sheets  
- Prevents duplicates and logs all processing activity  
- Fully automated with scheduled execution  

📁 [`Email-Automation/`](./Email-Automation/)

---

### 🌐 Remind → WordPress Automation
Automatically converts inbound Remind.com messages into published WordPress posts.

**Key Highlights:**
- Parses and cleans incoming messages from Gmail  
- Uses AI (Gemini) to generate clean post titles  
- Routes content to WordPress via Post-by-Email  
- Prevents duplicate posts and tracks processing state  

📁 [`RemindMsgIntoWordpressPost/`](./RemindMsgIntoWordpressPost/)

---

### 🧼 MLS Data Scrubber
Filters and cleans large datasets by removing unwanted or blacklisted entries.

**Key Highlights:**
- Removes rows based on email or domain blacklists  
- Preserves original data while generating cleaned output  
- Provides real-time logging and summary reporting  
- Designed for high-volume spreadsheet workflows  

📁 [`MLS-Email-Scrubber/`](./MLS-Email-Scrubber/)

---

### 📊 QR-Based Attendance System
A lightweight system for tracking attendance using QR codes and mobile devices.

**Key Highlights:**
- QR-based sign-in for fast, frictionless user interaction  
- Prevents duplicate entries automatically  
- Stores and organizes attendance data in Google Sheets  
- Simple deployment using Google Apps Script web apps  

📁 [`QR-Attendance/`](./QR-Attendance/)

---

### 📝 GForms to GSheets to Gmail (and back again)
Fully automated signup/registration system built using Apps Script, Google Sheets, Google Forms, and Gmail. 

**Key Highlights:**
- Custom HTML registration form built entirely with Apps Script
- Automatic parsing and scoring of submitted data
- Personalized outputs, including emails, links, and records
- Each participant receives a customized email based on the registration form data
- HTML button in email redirects to personalized prefilled Google Form
- Submission of Google Form is automatically detected and reflected in Google Sheets

📁 [`GForms-GSheets-Gmail`](./GForms-GSheets-Gmail/)

---

### 🧪 Mock Data Generator
Generates realistic, structured datasets for testing and development environments.

**Key Highlights:**
- Produces relational datasets (teams, users, events, players, etc.)  
- Includes both CLI and GUI interfaces  
- Useful for seeding databases and testing workflows  
- Supports configurable data volume and structure  

📁 [`MockTeamDataGenerator/`](./MockTeamDataGenerator/)

---

<!-- 
ADDING NEW PROJECTS (because I will forget this)

### Project Name
Short one-line description of what it does.

**Key Highlights:**
- Bullet point
- Bullet point
- Bullet point

📁 [`folder-name/`](./folder-name/)

-->

## Technologies Used in These Examples
- Python  
- Google Apps Script  
- REST APIs  
- Google Sheets / Workspace  
- Data automation and processing tools  

---

## Notes
These examples are adapted from real-world implementations and have been simplified for demonstration purposes. Sensitive information and client-specific details have been removed.

---

## Summary
This portfolio demonstrates one of my core capabilities:

_Building customized systems that replace manual work with reliable automation._

Not experiments. Not theory.  
Practical solutions that solve real operational problems.
