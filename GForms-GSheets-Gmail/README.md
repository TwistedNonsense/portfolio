# Final Takedown — Turf War Duals Registration System

A fully automated, production-ready team registration platform built for a live wrestling tournament — handling **data collection, validation, payments, and waiver processing** with zero manual intervention.

**_Scroll to the bottom to see screenshots!_**

---

## 🚀 Project Summary

This system powers registration for a **3v3 wrestling tournament**, replacing a fragmented, manual workflow with a single streamlined experience:

- Coaches register teams through a custom web app
- Data is validated and stored instantly
- Participants receive automated confirmation emails
- Payments are handled via pre-filled Venmo links
- Waivers are completed through pre-filled Google Forms

The result: **faster registration, fewer errors, and no administrative overhead on event day.**

---

## 🧠 My Contributions

I designed and built this system end-to-end, including:

- **Full-stack architecture** using Google Apps Script as both backend and hosting layer
- **Dynamic frontend** with responsive UI and real-time validation
- **Data modeling** across multiple Sheets with normalized + derived views
- **Automation pipelines** for email delivery, payment links, and waiver pre-fill
- **Custom workflow logic** to eliminate duplicate registrations and ensure data integrity

This project demonstrates my ability to take a real-world operational problem and turn it into a fully automated system.

---

## ⚙️ Key Features

### 1. Custom Registration Web App
- Built with Apps Script `HtmlService`
- Dynamic form driven by server-side configuration
- Division + weight class logic loaded at runtime
- Client-side validation before submission
- Fully responsive and branded UI

---

### 2. Automated Backend Processing
- Validates incoming data
- Prevents duplicate teams and participants
- Writes structured data to Google Sheets
- Triggers downstream workflows instantly

---

### 3. Structured Data System (Google Sheets)

Acts as a lightweight database with three layers:

- **Registrations** → Raw team submissions  
- **Wrestlers** → Flattened individual records via `ARRAYFORMULA`  
- **Divisions** → Config-driven reference data  

This structure allows both **human readability** and **programmatic access**.

---

### 4. Automated Email + Payment Workflow

Each participant receives a personalized HTML email including:

- Registration confirmation details
- **Pre-filled Venmo payment link**
- Venmo QR code fallback
- Direct waiver link

This removes the need for manual follow-up and ensures fast payment collection.

---

### 5. Pre-Filled Waiver System

- Google Form dynamically pre-filled per participant
- Embedded **integrity key** (`submissionId|email|weight`)
- Eliminates redundant data entry
- Links submissions back to registration records

---

## 🏗️ Architecture Overview

**Frontend**
- HTML / CSS / Vanilla JS
- Rendered via Apps Script templating (`include()`)

**Backend**
- Google Apps Script (V8 runtime)
- Handles routing, validation, and business logic

**Data Layer**
- Google Sheets as structured datastore
- Formula-driven transformations

**Integrations**
- MailApp (email automation)
- Venmo deep links (payments)
- Google Forms (waivers)

---

## 📦 File Structure

| File | Purpose |
|-----|--------|
| `Code.gs` | Backend logic and workflow automation |
| `Index.html` | Main UI layout and form |
| `Styles.html` | Styling and responsive design |
| `Script.html` | Client-side logic |
| `appsscript.json` | Runtime configuration |

---

## ⚡ Deployment

Deployed as a **Google Apps Script Web App**:

1. Attach script to a Google Sheet  
2. Run setup to initialize schema  
3. Deploy as Web App  
4. Share public URL  

No external hosting or infrastructure required.

---

## 🧩 Configuration-Driven Design

All event-specific behavior is controlled through a central config object:

- Event details (name, date, location)
- Divisions and weight classes
- Payment settings (Venmo integration)
- Email branding and assets
- Waiver form mappings

This allows the system to be **reused for future events with minimal changes**.

---

## 💡 Why This Project Matters

This wasn’t just a form. It replaced a real-world workflow that previously required:

- Manual data entry
- Back-and-forth communication
- Payment tracking headaches
- Waiver management issues

Now, the entire process runs automatically.

---

## Screenshots

**Custom HTML page created entirely within Apps Script**
![](https://github.com/TwistedNonsense/portfolio/blob/main/GForms-GSheets-Gmail/FT_AppsScript-Registration.png)

**Beginning of the Google Forms waiver**
![](https://github.com/TwistedNonsense/portfolio/blob/main/GForms-GSheets-Gmail/FT_GForms.png)

**Automatic email received by participants after the registration form is submitted**
![](https://github.com/TwistedNonsense/portfolio/blob/main/GForms-GSheets-Gmail/FT_Gmail-desktop.jpg)

**Google Sheets 'Registrations' tab**
![](https://github.com/TwistedNonsense/portfolio/blob/main/GForms-GSheets-Gmail/FT_Sheets-Registrations.png)

**Google Sheets 'Wrestlers' tab**
![](https://github.com/TwistedNonsense/portfolio/blob/main/GForms-GSheets-Gmail/FT_Sheets-Wrestlers.png)

**Google Sheets 'Waiver' tab**
![](https://github.com/TwistedNonsense/portfolio/blob/main/GForms-GSheets-Gmail/FT_Sheets-Waiver.png)

**Index HTML page in Apps Script**
![](https://github.com/TwistedNonsense/portfolio/blob/main/GForms-GSheets-Gmail/FT_AppsScript-Index.png)
