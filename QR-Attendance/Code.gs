function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('Wrestler Sign-In')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL)
    .addMetaTag('viewport', 'width=device-width, initial-scale=1, minimum-scale=1, maximum-scale=1, user-scalable=no');
}

function getWrestlerList() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sheet = findRegistrationSheet_(ss);

  const data = sheet.getDataRange().getValues();
  if (data.length < 2) return [];

  const headers = data[0];
  const firstNameCol = headers.indexOf('Athlete First Name');
  const lastNameCol = headers.indexOf('Athlete Last Name');

  if (firstNameCol === -1 || lastNameCol === -1) {
    throw new Error('Could not find "Athlete First Name" and/or "Athlete Last Name" columns.');
  }

  const seen = new Set();
  const wrestlers = [];

  for (let i = 1; i < data.length; i++) {
    const firstName = String(data[i][firstNameCol] || '').trim();
    const lastName = String(data[i][lastNameCol] || '').trim();

    if (!firstName && !lastName) continue;

    const fullName = `${firstName} ${lastName}`.replace(/\s+/g, ' ').trim();
    const key = fullName.toLowerCase();

    if (!seen.has(key)) {
      seen.add(key);
      wrestlers.push({
        firstName: firstName,
        lastName: lastName,
        fullName: fullName
      });
    }
  }

  wrestlers.sort((a, b) => {
    const lastCompare = a.lastName.localeCompare(b.lastName);
    if (lastCompare !== 0) return lastCompare;
    return a.firstName.localeCompare(b.firstName);
  });

  return wrestlers;
}

function signInWrestler(fullName) {
  if (!fullName || !String(fullName).trim()) {
    throw new Error('No wrestler name was provided.');
  }

  const cleanedName = String(fullName).replace(/\s+/g, ' ').trim();
  const parts = cleanedName.split(' ');
  const firstName = parts[0] || '';
  const lastName = parts.slice(1).join(' ') || '';

  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const attendanceSheet = getOrCreateAttendanceSheet_(ss);
  const timezone = ss.getSpreadsheetTimeZone();

  const now = new Date();
  const todayString = Utilities.formatDate(now, timezone, 'yyyy-MM-dd');

  const headers = attendanceSheet.getRange(1, 1, 1, attendanceSheet.getLastColumn()).getValues()[0];
  const timestampCol = headers.indexOf('Timestamp');
  const practiceDateCol = headers.indexOf('Practice Date');
  const firstNameCol = headers.indexOf('Athlete First Name');
  const lastNameCol = headers.indexOf('Athlete Last Name');
  const fullNameCol = headers.indexOf('Full Name');

  if (
    timestampCol === -1 ||
    practiceDateCol === -1 ||
    firstNameCol === -1 ||
    lastNameCol === -1 ||
    fullNameCol === -1
  ) {
    throw new Error(
      'The Attendance sheet must contain these headers: Timestamp, Practice Date, Athlete First Name, Athlete Last Name, Full Name'
    );
  }

  if (hasAlreadySignedInToday_(attendanceSheet, fullNameCol, practiceDateCol, cleanedName, todayString, timezone)) {
    return {
      success: false,
      duplicate: true,
      message: `${cleanedName} is already signed in for today.`
    };
  }

  const rowValues = new Array(headers.length).fill('');
  rowValues[timestampCol] = now;
  rowValues[practiceDateCol] = todayString;
  rowValues[firstNameCol] = firstName;
  rowValues[lastNameCol] = lastName;
  rowValues[fullNameCol] = cleanedName;

  attendanceSheet.appendRow(rowValues);

  return {
    success: true,
    duplicate: false,
    message: `${cleanedName} has been signed in for ${todayString}.`
  };
}

function hasAlreadySignedInToday_(sheet, fullNameCol, practiceDateCol, fullName, practiceDateString, timezone) {
  const lastRow = sheet.getLastRow();
  const lastCol = sheet.getLastColumn();

  if (lastRow < 2) return false;

  const data = sheet.getRange(2, 1, lastRow - 1, lastCol).getValues();
  const targetName = String(fullName).trim().toLowerCase();
  const targetDate = String(practiceDateString).trim();

  for (let i = 0; i < data.length; i++) {
    const row = data[i];

    const existingName = String(row[fullNameCol] || '').replace(/\s+/g, ' ').trim().toLowerCase();
    const rawPracticeDate = row[practiceDateCol];

    let existingDate = '';

    if (rawPracticeDate instanceof Date) {
      existingDate = Utilities.formatDate(rawPracticeDate, timezone, 'yyyy-MM-dd');
    } else {
      existingDate = String(rawPracticeDate || '').trim();
    }

    if (existingName === targetName && existingDate === targetDate) {
      return true;
    }
  }

  return false;
}

function findRegistrationSheet_(ss) {
  const sheets = ss.getSheets();

  for (const sheet of sheets) {
    const lastCol = sheet.getLastColumn();
    if (lastCol === 0) continue;

    const headers = sheet.getRange(1, 1, 1, lastCol).getValues()[0];
    if (
      headers.includes('Athlete First Name') &&
      headers.includes('Athlete Last Name')
    ) {
      return sheet;
    }
  }

  throw new Error('No sheet found containing both "Athlete First Name" and "Athlete Last Name" headers.');
}

function getOrCreateAttendanceSheet_(ss) {
  let sheet = ss.getSheetByName('Attendance');

  if (!sheet) {
    sheet = ss.insertSheet('Attendance');
  }

  if (sheet.getLastRow() === 0) {
    sheet.appendRow([
      'Timestamp',
      'Practice Date',
      'Athlete First Name',
      'Athlete Last Name',
      'Full Name'
    ]);
    return sheet;
  }

  const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];

  const requiredHeaders = [
    'Timestamp',
    'Practice Date',
    'Athlete First Name',
    'Athlete Last Name',
    'Full Name'
  ];

  const missingHeaders = requiredHeaders.filter(header => !headers.includes(header));

  if (missingHeaders.length > 0) {
    throw new Error(
      `The Attendance sheet is missing these required headers: ${missingHeaders.join(', ')}`
    );
  }

  return sheet;
}
