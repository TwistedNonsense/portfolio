# Mat Assignments

A real-time event operations platform for managing wrestling tournaments, designed to provide live visibility, centralized control, and seamless coordination between event staff and attendees.

Built as a companion system to **[Bout Builder](https://github.com/TwistedNonsense/portfolio/blob/main/BoutBuilder/README.md)**, Mat Assignments focuses on the execution layer of live events, where timing, clarity, and accuracy are critical.

**_Scroll to the bottom to see screenshots!_**

---

## Overview

Mat Assignments is a full-stack application that transforms chaotic, manual wrestling tournament coordination into a structured, real-time system.

It provides:

- A **live public interface** for attendees (no login required)
- A **centralized admin console** for tournament directors
- **Real-time synchronization** with upstream event data (Bout Builder)

The system is designed to operate reliably in fast-paced, high-noise environments where information must be instantly accessible and constantly updated.

---

## Core Functionality

### Real-Time Mat Assignment System
- Live mat board displaying:
  - Now Wrestling
  - On Deck
  - In the Hole
- Automatic refresh for continuous updates without user interaction
- Centralized control over all mat queues from a single interface

### Event Operations Console
- Assign, move, and manage bouts across multiple mats in real time
- Auto-advance logic to reduce manual intervention during event flow
- Queue management designed for rapid decision-making under time pressure
- Ability to scratch, reassign, or temporarily remove bouts without data loss

### Public Event Interface
- Fully accessible, no-login public site for:
  - Live mat status
  - Full bout listings
  - Wrestler roster lookup
  - Search-based athlete tracking
- Optimized for mobile use in crowded, real-world environments

### Announcement & Communication System
- Real-time broadcast messaging to all attendees
- Instant propagation of updates (schedule changes, delays, alerts)
- Template-driven messaging for rapid communication during events

### Dynamic Match Creation
- Support for on-the-fly bout creation:
  - Madison-style handbouts
  - Exhibition matches for dual-meet formats
- Immediate integration into event workflow and queue system

---

## System Integration

Mat Assignments is tightly integrated with Bout Builder, forming a two-layer architecture:

### Data Layer (Bout Builder)
- Wrestlers, teams, and bout definitions
- Event structure and configuration

### Execution Layer (Mat Assignments)
- Real-time mat control
- Live updates and visibility
- Operational decision-making

Key integration features:
- One-click synchronization of roster and bout data  
- Shared data consistency across systems  
- Bidirectional updates for dynamically created matches  
- Automatic application of team branding across public interfaces  

---

## Engineering Highlights

### Real-Time System Design
- Built to handle continuous state updates in a live event environment  
- Designed to minimize latency between admin actions and public visibility  

### Workflow Optimization
- Reduces cognitive load on event staff by:
  - Centralizing all controls
  - Eliminating redundant data entry
  - Providing clear, actionable UI states  

### Fault-Tolerant Operations
- Supports mid-event changes without breaking system state  
- Allows safe reassignment, cancellation, and recovery of matches  

### User-Centric Design
- Public interface requires zero onboarding  
- Admin tools prioritize speed, clarity, and minimal interaction cost  
- Responsive design for phones, tablets, and large displays  

---

## Tech Stack

- **Frontend:** Next.js (App Router), TypeScript  
- **Backend:** Node.js  
- **Database:** PostgreSQL  
- **ORM:** Prisma  
- **Styling:** Tailwind CSS, component-based UI system  
- **Authentication:** NextAuth.js  
- **Deployment:** Containerized (Docker-ready)  

---

## Use Case

Designed for:

- Wrestling tournament directors  
- Event staff managing multi-mat competitions  
- Coaches, athletes, and spectators needing real-time visibility  

---

## Project Significance

This project demonstrates:

- Real-time system design for live operational environments  
- Integration between independent services (data layer + execution layer)  
- Complex state management under continuous updates  
- Building software for high-pressure, time-sensitive use cases  
- Translating real-world event workflows into reliable software systems  

---

## Summary

Mat Assignments is an execution-layer system that turns live event coordination into a controlled, observable process.

It showcases the ability to design and build:
- Real-time applications  
- Integrated multi-system architectures  
- High-clarity interfaces for non-technical users  
- Software that performs reliably under real-world pressure  

---

## Screenshots

**IDE Screenshot**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_IDE.png)

### Admin Control Interface

**Tournament Director Dashboard**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_dash.jpg) 

**Mat Queue Manual Grid Edit**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_mat-grid.jpg)

**Setup Screen**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_setup.jpg)

**Handbouts**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_handbouts.jpg)

**Logs**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_logs.jpg)

### Public Pages (desktop & mobile)

**Mats Queue (desktop)**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_public-mats.jpg)

**Mats Queue (mobile)**

![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_public-mats-mobile.jpg)

**Roster (desktop)**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_public-roster.jpg)

**Bout List (desktop)**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_public-bouts.jpg)

**News & Announcements (desktop)**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_public-news.jpg)

**Search (desktop)**
![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_public-search.jpg)

**Search (mobile)**

![](https://github.com/TwistedNonsense/portfolio/blob/main/LiveMatAssignments/Screenshots/BBMA_public-search-mobile.jpg)
