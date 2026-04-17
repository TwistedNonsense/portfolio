function onOpen() {
  const ui = SpreadsheetApp.getUi();
  ui.createMenu('Scrubber')
    .addItem('🧼  Scrub Data Against Blacklist', 'scrubMLSData')
    .addItem('♻️  Clear MLS & Cleaned Data', 'clearMLSAndCleaned')
    .addToUi();
}

function scrubMLSData() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const dashboardSheet = ss.getSheetByName('🎛️ Dashboard');
  const blacklistSheet = ss.getSheetByName('🏴‍☠️ Blacklist');
  const mlsSheet = ss.getSheetByName('🚀 MLS Data');
  const cleanedSheet = ss.getSheetByName('🧼 MLS Cleaned');

  if (!mlsSheet || !cleanedSheet || !blacklistSheet || !dashboardSheet) {
    SpreadsheetApp.getUi().alert("One or more required sheets are missing.");
    return;
  }

  const logStartRow = 15;
  const logCol = 2;
  dashboardSheet.getRange(logStartRow, logCol, dashboardSheet.getMaxRows() - logStartRow + 1, 1).clearContent();
  const logBuffer = [];
  const log = (msg) => logBuffer.push([msg]);

  dashboardSheet.getRange("E12").clearContent();

  log("🧹 Clearing old logs...");
  log("📥 Loading blacklist...");
  const emailBlacklist = new Set(
    blacklistSheet.getRange('A2:A').getValues().flat().filter(e => e).map(e => e.toLowerCase().trim())
  );
  const domainBlacklist = new Set(
    blacklistSheet.getRange('B2:B').getValues().flat().filter(d => d).map(d => d.toLowerCase().trim())
  );
  log(`🏴‍☠️ Blacklist: ${emailBlacklist.size} emails, ${domainBlacklist.size} domains`);
  log("🧽 Starting email scrub...");

  const data = mlsSheet.getDataRange().getValues();
  if (data.length < 2) {
    log("⚠️ No data found in 'MLS Data'.");
    SpreadsheetApp.getUi().alert("No data to scrub!");
    return;
  }

  const header = data[0];
  const rows = data.slice(1);
  const emailColIndex = 13; // Column N
  const cleanedRows = [];

  rows.forEach((row, i) => {
    const rowIndex = i + 2;
    const emailRaw = row[emailColIndex];
    if (!emailRaw) {
      log(`Row ${rowIndex}: No email found. 🔎`);
      return;
    }

    const email = emailRaw.toString().toLowerCase().trim();
    const domain = email.includes('@') ? email.substring(email.indexOf('@')).trim() : '';
    const isEmailBlacklisted = emailBlacklist.has(email);
    const isDomainBlacklisted = domainBlacklist.has(domain);

    log(`Row ${rowIndex}: 📧${email} 🌐${domain} | Email match: ${isEmailBlacklisted}, Domain match: ${isDomainBlacklisted}`);

    if (!isEmailBlacklisted && !isDomainBlacklisted) {
      cleanedRows.push(row);
    } else {
      log(`Row ${rowIndex}: Scrubbed! ❌`);
    }
  });

  cleanedSheet.clearContents();
  cleanedSheet.appendRow(header);
  if (cleanedRows.length > 0) {
    cleanedSheet.getRange(2, 1, cleanedRows.length, header.length).setValues(cleanedRows);
  }

  const summary = `✨ Scrub complete! ${cleanedRows.length} clean rows written to 'MLS Cleaned'.`;
  log(summary);
  dashboardSheet.getRange("E12").setValue(summary);

  // Batch-write log messages to dashboard
  dashboardSheet.getRange(logStartRow, logCol, logBuffer.length, 1).setValues(logBuffer);

  SpreadsheetApp.getUi().alert("Scrub complete! ✨");
}


function clearMLSAndCleaned() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sheetsToClear = ['MLS Data', 'MLS Cleaned'];

  sheetsToClear.forEach(name => {
    const sheet = ss.getSheetByName(name);
    if (sheet) {
      const range = sheet.getDataRange();
      const numRows = range.getNumRows();
      if (numRows > 1) {
        sheet.getRange(2, 1, numRows - 1, sheet.getMaxColumns()).clearContent();
      }
    }
  });

  SpreadsheetApp.getUi().alert("MLS Data and Cleaned tabs have been cleared (headers retained).");
}
