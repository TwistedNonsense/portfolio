# Gloucester Wrestling Attendance System

A simple QR-code-based sign-in system for wrestlers to mark their attendance at practice sessions. This system uses Google Sheets and Google Apps Script to make it easy for athletes to check in quickly.

Scroll to the bottom for screenshots and sample images.

## What This Does

When wrestlers arrive at practice, they can:
1. Scan a QR code on their phone or tablet to open the sign-in page
2. Select their name from a dropdown list
3. Tap "Sign In"
4. Their attendance is automatically recorded in a Google Sheet

The system prevents duplicate sign-ins on the same day, so each wrestler can only check in once per practice.

## How It Works

This system uses a single Google Sheet with two tabs:

1. **Registration Sheet** - Contains the list of all registered wrestlers with their first and last names. This sheet is automatically **populated from a Google Form** used for registration and signups. The dropdown menu pulls names from this sheet.

2. **Attendance Sheet** - Automatically created by the system. Every time someone signs in, it records:
   - The date and time they signed in
   - Their practice date
   - Their first name, last name, and full name

Because both the registration form and attendance data live in the same Google Sheet, coaches can easily view registrations and attendance lists side-by-side.

## Requirements

To use this system, you need:

- A Google account
- A Google Form for wrestler registrations (with fields for "Athlete First Name" and "Athlete Last Name")
- The Google Form linked to a Google Sheet
- The ability to deploy a Google Apps Script as a web app

## Setup Instructions

1. **Create a Google Form** for wrestler registration
   - Add fields for "Athlete First Name" and "Athlete Last Name"
   - Link the form to a new Google Sheet (Google Forms does this automatically)
   - Share the form with wrestlers to collect registrations (see example social media post image with QR code)

2. **Add the code files**
   - In your Google Sheet, go to Extensions > Apps Script
   - Copy the contents of `Code.gs` into the script editor
   - Create a new HTML file named `Index` and copy the contents of `Index.html` into it

3. **Deploy as a web app**
   - In the Apps Script editor, click "Deploy" > "New deployment"
   - Select "Web app" as the type
   - Set "Execute as" to "Me" (your account)
   - Set "Who has access" to "Anyone" (so wrestlers can open it without signing in)
   - Click "Deploy" and copy the web app URL

4. **Share the URL via QR code**
   - Create a QR code that links to your deployed web app URL
   - Display the QR code at the practice location (see Attendance QR code printout PDF for example)
   - Wrestlers simply scan the QR code with their phone camera to open the sign-in page
   - This makes it quick and easy. No typing required!

## Customization

The web page is branded for Gloucester Wrestling with navy blue and gold colors. You can customize:
- The banner image (change `BANNER_URL` in Index.html)
- The lion image (change `IMAGE1_URL` in Index.html)
- The colors and text in the HTML/CSS
- The notice message about registration

## Notes

- Only wrestlers whose names appear in the registration sheet can sign in
- If a wrestler's name is missing, they need to complete a registration form first
- The system automatically creates an "Attendance" sheet if one doesn't exist
- Each wrestler can only sign in once per day (duplicate sign-ins are blocked)

## Files

- `Index.html` - The web page that wrestlers see when they sign in
- `Code.gs` - The backend code that handles reading names and recording attendance

## Screenshots

### Registration (social media example)
This is an example of the social media image I created to promote the registration form. The QR code (in the real image) links to the Google Form for wrestler registration.
![](https://github.com/Gambone-Automation/portfolio/blob/main/QR-Attendance/RegistrationQR_social-media.png)

### Google Sheets File
These images show the Google Sheet that's connected to the Google Form. I renamed the default "Form Responses" sheet to "Registrations" for clarity.
![](https://github.com/Gambone-Automation/portfolio/blob/main/QR-Attendance/Sheets_Registrations.jpg)
![](https://github.com/Gambone-Automation/portfolio/blob/main/QR-Attendance/Sheets_Attendance.jpg)

### Attendance Sign-in Page
This screenshot shows the Attendance/Sign-In page that wrestlers see when they scan the QR code.
![](https://github.com/Gambone-Automation/portfolio/blob/main/QR-Attendance/Attendance_screenshot.jpg)

