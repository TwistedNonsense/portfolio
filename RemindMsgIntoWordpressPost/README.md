# Remind → WordPress Relay (Apps Script)

This Google Apps Script project automates turning **Remind.com** messages into **WordPress posts** via the Post‑by‑Email feature.  

It runs entirely inside Google Apps Script, reading from the Gmail inbox, formatting content, generating titles with Google Gemini, and creating Wordpress posts with the specialized **Post By Email** feature.

_NOTE:_ In your Remind.com account, you **must** enable the option to receive messages as emails. 

**Scroll to the bottom for screenshots!**

---

## 🧩 Overview

### Purpose
Teachers and coaches often use **Remind.com** for quick team updates. This script:
- Finds those Remind messages in Gmail.
- Determines which class they belong to.
- Cleans and normalizes the message text.
- Uses **Google Gemini** to create a concise, well‑formed post title.
- Sends the cleaned content to WordPress “Post by Email” address.
- Labels and records each processed message to prevent duplicates.

### Automation
A time trigger can be configured (default: every 30 minutes) to run automatically.

---

## ⚙️ Core Features

| Function | Description |
|---|---|
| **Class routing** | Messages are matched to a configured class name and routed to its WordPress address (`ROUTES_BY_CLASS`). |
| **Gemini integration** | Uses Gemini 2.5 Pro → Flash → Flash‑Lite fallback for title generation. |
| **Thread handling** | Combines multiple messages in the same Gmail thread into one cohesive post body. |
| **Cleaning & formatting** | Removes Remind footers, replies, unsubscribe lines, and redundant whitespace. |
| **Caps normalization** | Converts ALL‑CAPS Remind messages into readable sentence case while preserving acronyms (e.g., ID, GMS, PTO). |
| **Duplicate protection** | Uses both a Gmail label (`wp-posted`) and stored message IDs to avoid re‑posting. |
| **Manual test mode** | Run `processRemind()` manually or route output to a test address for preview. |

---

## 🧠 How It Works

1. **Search Gmail**  
   Finds recent Remind emails using this query:
   ```text
   from:*@mail.remind.com newer_than:5d -label:wp-posted
   ```

2. **Parse class**  
   Extracts the class name from the subject line (handles `'s` and `'` endings such as `Jones'`).

3. **Clean content**  
   Strips Remind footers, removes blank lines, and normalizes ALL‑CAPS messages when appropriate.

4. **Combine threads**  
   If multiple messages exist in the same thread, their contents are merged seamlessly (no decorative separators).

5. **Generate a title**  
   Sends the combined message body to Gemini 2.5 Pro (falling back to Flash, then Flash‑Lite).  
   If Gemini cannot create a title, a deterministic fallback title is used.

6. **Email to WordPress**  
   Sends a new email to the mapped WordPress Post‑by‑Email address with:
   ```
   Subject: <generated title>
   Body:    <cleaned content>

   [category <category>][tags <tags>]
   ```

7. **Mark as processed**  
   Adds the Gmail label `wp-posted` and saves message IDs in Script Properties to prevent duplicates.

---

## 🧰 Configuration

Edit the `ROUTES_BY_CLASS` constant:

```javascript
const ROUTES_BY_CLASS = {
  "AP Calculus": {
    to: "abc123@post.wordpress.com",
    category: "high school",
    tags: ["ap calculus","high school"]
  },
  "Varsity Soccer": {
    to: "zyx987@post.wordpress.com",
    category: "sports",
    tags: ["soccer", "varsity"]
  }
};
```

### Components
The core components for this functionality will be in Google Apps Script project. 

A [**Google Cloud Project**](https://console.cloud.google.com) must also exist exclusively for this purpose. This GCP is mandatory, and will be automatically created by [**Google AI Studio**](https://aistudio.google.com/projects) as a requirement for generating a **Gemini API Key**. 

### Environment Setup
1. Open [Google Apps Script](https://script.google.com/).  
2. Paste the full script into a new project.  
3. In **Project Settings → Script properties**, add:
   ```
   GEMINI_API_KEY = <your Google AI Studio key>
   ```

---

## 🧪 Testing

1. **Manual run**  
   Choose `processRemind` from the Run dropdown and execute.  
   View logs via **View → Logs**.

2. **Safe test routing**  
   Temporarily change the `to:` addresses in `ROUTES_BY_CLASS` to your own email to preview results before posting to WordPress.

3. **Repeat tests**  
   Remove the Gmail label `wp-posted` from any test messages you want reprocessed (ensure they still match the search window).

---

## 🕒 Automation

Run this once to set the 30‑minute trigger:

```javascript
createTimeTrigger_30min();
```

---

## 📂 Labels and State

| Label / Key | Purpose |
|---|---|
| `wp-posted` | Marks Gmail threads already posted. |
| `wp-error` | Marks threads that encountered errors. |
| `processedIds` | Stored JSON array of processed message IDs in Script Properties. |

---

## 🧹 Maintenance

- **Log inspection:** use *View → Logs* to monitor Gemini responses or errors.  
- **Label cleanup:** remove `wp-posted` to re‑run specific messages.  
- **Quota awareness:** Gemini free tier allows ~50 requests/day per model. Only mapped classes invoke Gemini.

---

## 🏁 Summary

This script converts Remind.com announcements into ready‑to‑publish WordPress posts with minimal effort.  
It integrates Gmail, Gemini, and WordPress for a clean, automated communications workflow.

## Screenshots
This is a real Remind message received in my Gmail inbox that was sent by the youth wrestling coach. 
![](https://github.com/Gambone-Automation/portfolio/blob/main/RemindMsgIntoWordpressPost/Remind-to-Gmail.jpg)

This is the outbound email that was automatically generated by Apps Script and sent to the coach's specific Wordpress "post-by-email" address 15 minutes later. 
![](https://github.com/Gambone-Automation/portfolio/blob/main/RemindMsgIntoWordpressPost/Gmail-to-WP.jpg)

This the post list and post page from the Wordpress website. 
![](https://github.com/Gambone-Automation/portfolio/blob/main/RemindMsgIntoWordpressPost/WP_list.jpg)
![](https://github.com/Gambone-Automation/portfolio/blob/main/RemindMsgIntoWordpressPost/WP_posted.jpg)
