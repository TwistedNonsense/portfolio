# MLS Email Scrubber

A **Google Sheets** & **Apps Script** feature that scrubs MLS (Multiple Listing Service) data by removing entries with blacklisted email addresses or domains.

**Scroll to the bottom for screenshots.**

## Overview

This tool is designed for real estate professionals who need to filter MLS contact data. It scans email addresses in your MLS data and removes any entries that match a configurable blacklist of specific emails or entire domains.

## Features

- **Email Blacklisting**: Remove entries with specific email addresses
- **Domain Blacklisting**: Remove all entries from specific domains (e.g., `@spam.com`)
- **Real-time Logging**: View detailed scrubbing progress in the Dashboard
- **One-click Operation**: Simple menu-driven interface
- **Data Preservation**: Original MLS data is preserved; only filtered results are written to the cleaned sheet

## Setup

### Installation

1. Open the Google Sheets file
2. Go to **Extensions** > **Apps Script**
3. Replace the contents of the `Code.gs` file with the script from this repository
4. Save the script project
5. Refresh your Google Sheets tab
6. A new **Scrubber** menu will appear in the toolbar

## Usage

### Sheet Structure

The spreadsheet requires four sheets with specific names:

- **🎛️ Dashboard**: Displays scrubbing logs and summary
- **🏴‍☠️ Blacklist**: Contains blacklisted emails (Column A) and domains (Column B)
- **🚀 MLS Data**: Your raw MLS data to be scrubbed (emails in Column N)
- **🧼 MLS Cleaned**: Filtered results after scrubbing

### Blacklist Configuration

1. Navigate to the **🏴‍☠️ Blacklist** sheet
2. Add email addresses to **Column A** (one per row)
3. Add domains to **Column B** (one per row, include the `@` symbol)
4. Example:
   - Column A: `spam@example.com`, `john.doe@suspicious.net`
   - Column B: `@marketing.com`, `@promo.org`

### Running the Scrubber

1. Ensure your MLS data is in the **🚀 MLS Data** sheet with email addresses in **Column N**
2. Click the **Scrubber** menu in the toolbar
3. Select **🧼 Scrub Data Against Blacklist**
4. Watch the progress log in the **🎛️ Dashboard** sheet
5. Cleaned data will appear in the **🧼 MLS Cleaned** sheet

### Clearing Data

To clear the MLS Data and MLS Cleaned sheets (keeping headers):

1. Click the **Scrubber** menu
2. Select **♻️ Clear MLS & Cleaned Data**

## How It Works

1. The script reads the blacklist from the Blacklist sheet
2. It scans each row in the MLS Data sheet
3. For each row, it extracts the email from Column N
4. It checks if the email or its domain matches any blacklist entry
5. Non-matching rows are copied to the MLS Cleaned sheet
6. Matching rows are logged but excluded from the cleaned data
7. A summary is displayed in the Dashboard

## Technical Details

- **Email Column**: Column N (index 13) in the MLS Data sheet
- **Case Insensitive**: All email and domain comparisons are case-insensitive
- **Whitespace Handling**: Leading/trailing whitespace is trimmed automatically
- **Logging**: Detailed logs are written to the Dashboard sheet starting at row 15

## Screenshots
Dashboard, very simple. No frills. This was quick & dirty, but it works, and could be polished up later if needed.
![](https://github.com/Gambone-Automation/portfolio/blob/main/MLS-Email-Scrubber/MLS-Scrub_dashboard.jpg)

MLS Data. This is how the MSL export looks when it's imported into Google Sheets.
![](https://github.com/Gambone-Automation/portfolio/blob/main/MLS-Email-Scrubber/MLS-Scrub_MLS.jpg)

Blacklist, very simple 2-column sheet with basic instructions. 
![](https://github.com/Gambone-Automation/portfolio/blob/main/MLS-Email-Scrubber/MLS-Scrub_blacklist.jpg)
