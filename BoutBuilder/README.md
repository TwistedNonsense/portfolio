# Bout Builder

A full-stack web application for managing youth wrestling leagues, tournaments, and match operations. Bout Builder is designed to replace fragmented, manual workflows with a structured, scalable system.

Bout Builder is the frontend for wrestling league management. It is designed to be used in conjunction with **[Mat Assignments](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/README.md)**, which provides seamless real-time event operations for managing wrestling tournaments.

**_Scroll to the bottom for screenshots!_**

---

## Overview

Bout Builder is a production-oriented platform built to streamline the entire lifecycle of youth wrestling events:

- Roster management
- Event registration
- Match pairing
- Event-day operations

The system was designed around real-world league workflows, where data inconsistency, last-minute changes, and manual coordination are the norm.

---

## Core Functionality

### Roster & Athlete Management
- Centralized database of wrestlers with structured attributes (age, weight, skill level, team)
- Standardized roster format across all teams
- Support for full rosters and event-specific subsets
- Persistent data model across events and sessions

### Event & Registration System
- Create and manage tournaments and dual meets
- Team-based and wrestler-level registration workflows
- Dynamic participant selection from existing rosters
- Validation to ensure consistent and complete submissions

### Match Pairing Engine (Madison System)
- Automated bout generation using a **Madison-style pairing system**
- Matches based on multiple constraints:
  - Age
  - Weight
  - Skill level
  - Team separation
- Designed to produce fair, competitive matchups while minimizing manual intervention

### Event Operations & Mat Assignment
- Configurable mat assignment logic:
  - Division-based mat grouping
  - Encoded bout numbering system (e.g., mat-based identifiers)
- Structured bout tracking for real-time event execution
- Designed for fast lookup and minimal confusion during live events

### Data Integrity & Workflow Design
- Enforced data consistency across all inputs
- Reduction of duplicate or malformed data submissions
- Clear separation between persistent data (rosters) and transactional data (events)

---

## Key Engineering Highlights

### Real-World Workflow Translation
This project demonstrates the ability to take an unstructured, human-driven process and convert it into a deterministic system with clear rules and constraints.

### Scalable Data Modeling
- Relational schema designed to support:
  - Multi-team leagues
  - Reusable athlete records
  - Event-specific data isolation
- Built with long-term extensibility in mind (additional event types, formats, analytics)

### Automation Over Manual Processes
- Eliminates:
  - Email-based roster submissions
  - Manual spreadsheet manipulation
  - Ad-hoc match creation
- Replaces them with structured inputs and automated outputs

### UX for Non-Technical Users
- Designed for coaches and event staff with minimal technical experience
- Focus on:
  - Clarity
  - Speed of use
  - Error prevention

---

## Tech Stack

- **Backend:** Python (Flask)
- **Database:** MySQL (Google Cloud SQL compatible)
- **ORM:** SQLAlchemy
- **Frontend:** HTML, Bootstrap, Jinja templating
- **Infrastructure:** Google Cloud (Cloud Run, managed SQL)
- **Version Control:** Git / GitHub

---

## Use Case

Bout Builder is built for:

- Youth wrestling leagues
- Tournament directors
- Coaches managing multi-athlete rosters
- Organizations running recurring competitive events

---

## Project Significance

This project highlights:

- Full-stack system design and implementation  
- Database-driven application architecture  
- Workflow automation for operational efficiency  
- Translation of domain-specific rules into software logic  
- Building tools for real users in time-sensitive environments  

---

## Summary

Bout Builder is not just a CRUD application. It is an intricate, comprehensive workflow engine for managing complex, real-world event logistics.

It demonstrates the ability to design and build systems that are:
- Multi-faceted
- Structured
- Scalable
- User-focused
- Operationally effective

## Screenshots

**Coach Dashboard**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-Dash.jpg)  

**Team Roster**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-Roster.jpg)

**Edit Wrestler**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-EditWrestler.jpg)

**Events List**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-EventsList.jpg)

**Event Details**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-EventDetails.jpg)

**Match Preparation**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-MatchPrep.jpg)

**Bout List**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-BoutList.jpg)

**Handbouts**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-Handbouts.jpg)

**Venue Details**
![](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/Screenshots/BB-Venue.jpg)
