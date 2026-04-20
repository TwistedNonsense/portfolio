# APA Dues Tracker

A full-featured web application for managing American Poolplayers Association (APA) league operations, including dues tracking, team management, session automation, and financial reporting.

This project demonstrates the design and development of a workflow-driven system that replaces fragmented spreadsheets with a centralized, scalable solution.

**_Scroll to the bottom for Screenshots!_**

---

## Overview

APA Dues Tracker is built for league operators who need to manage teams, divisions, and payments across multiple sessions with accuracy and efficiency.

The application consolidates operational workflows into a single system, eliminating manual calculations and reducing administrative overhead.

---

## Key Capabilities

### Dues & Payment Tracking
- Track weekly dues for all teams across divisions and sessions  
- Record payments with multiple methods (cash, check, digital, etc.)  
- Apply automatic credits (bye weeks, MVP awards)  
- Prevent duplicate payment entries  
- Maintain full payment history and audit trail  

### Team Management
- Add, update, and organize teams within divisions  
- Handle mid-session team additions with prorated adjustments  
- Maintain session-specific notes and balances  
- Preserve historical data across sessions  

### Division & Session Management
- Configure divisions by format, location, and schedule  
- Create new sessions with automated setup:
  - Carry forward teams from previous sessions  
  - Apply carryover balances automatically  
  - Initialize schedules and structure in one step  

### Reporting & Insights
- Visualize collected vs. outstanding dues over time  
- Analyze payment trends by division, format, and region  
- Track performance across sessions and weeks  
- Monitor payment method distribution  

### Authentication & Access Control
- Secure login system with hashed credentials  
- Role-based access support  
- Activity logging for accountability  

---

## Why This Matters

This project highlights the ability to:

- Build advanced, intuitive interfaces for non-technical users
- Replace spreadsheet-based workflows with structured systems  
- Design complex, multi-table databases with relationships and constraints  
- Automate financial calculations to eliminate human error  
- Design data models that support historical tracking and scalability    
- Translate real-world operational processes into software  

---

## Tech Stack

- **Backend:** Python (Flask)  
- **Database:** MySQL with SQLAlchemy ORM  
- **Frontend:** HTML, Bootstrap, JavaScript  
- **Data Visualization:** Chart.js  
- **Authentication:** Flask-Login  

Only a small sample of sanitized files are included here for illustration purposes. 

---

## Use Case

Designed for league operators managing multiple teams and divisions who need:

- Accurate financial tracking  
- Faster session setup  
- Clear visibility into league performance  
- Reduced administrative workload  

---

## Project Context

This application was developed as a real-world solution for managing recurring league operations. It reflects practical challenges such as:

- Handling rolling balances between sessions  
- Managing partial participation and credits  
- Supporting bulk data entry under time constraints  

---

## Summary

APA Dues Tracker demonstrates how a complex, spreadsheet-driven process can be transformed into a structured, reliable web application.

It showcases UI/UX design,backend architecture, database design, and workflow automation in a real operational environment.

---

## Screenshots

This shows the Dues Statistics page, which provides an overview of dues collected, outstanding, and payment trends for the selected session.
![](https://github.com/TwistedNonsense/portfolio/blob/main/APA-Dues-Tracker/Screenshots/Stats.jpg)

This shows the main dues summary page, filtered by division and session. 
![](https://github.com/TwistedNonsense/portfolio/blob/main/APA-Dues-Tracker/Screenshots/Dues.jpg)

This shows the quick entry modal, used to enter a single payment for the selected team. 
![](https://github.com/TwistedNonsense/portfolio/blob/main/APA-Dues-Tracker/Screenshots/Quick.jpg)

This shows the Team Payment modal, used to enter payment for a specific team in a specific week. 
![](https://github.com/TwistedNonsense/portfolio/blob/main/APA-Dues-Tracker/Screenshots/TeamPmt.jpg)

This shows the Division Payment modal, used to enter payments for all teams in a division for a specific week. 
![](https://github.com/TwistedNonsense/portfolio/blob/main/APA-Dues-Tracker/Screenshots/DivPmt.jpg)

This is the Teams page, which shows teams filtered by session, division, format, weekday, and county. 
![](https://github.com/TwistedNonsense/portfolio/blob/main/APA-Dues-Tracker/Screenshots/Teams.jpg)

This is the Divisions page, which shows divisions filtered by session, format, weekday, and county. 
![](https://github.com/TwistedNonsense/portfolio/blob/main/APA-Dues-Tracker/Screenshots/Divisions.jpg)
