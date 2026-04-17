/** ================== CONFIG ================== **/
const DEBUG = true; // set to false to silence logs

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

const SEARCH_QUERY = 'from:*@mail.remind.com newer_than:5d -label:wp-posted';
const LABEL_POSTED = 'wp-posted';
const LABEL_ERROR  = 'wp-error';
const STATE_KEY    = 'processedIds';     // JSON array of message IDs (cap to 5000)

// Gemini models in fallback order
const GEMINI_MODELS = [
  'models/gemini-2.5-pro',
  'models/gemini-2.5-flash',
  'models/gemini-2.5-flash-lite'
];

const TITLE_MAX = 90;

/** ================== LOGGING ================== **/
function log_(msg, obj) {
  if (!DEBUG) return;
  if (obj !== undefined) console.log(msg, obj);
  else console.log(msg);
}

/** =============== SCHEDULER =================== **/
function createTimeTrigger_30min() {
  const fn = 'processRemind';
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === fn)
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger(fn).timeBased().everyMinutes(30).create();
  log_('Time trigger set: processRemind every 30 minutes');
}

/** =============== ENTRYPOINT ================== **/
function processRemind() {
  const posted = getOrCreateLabel_(LABEL_POSTED);
  const errLbl = getOrCreateLabel_(LABEL_ERROR);
  const state  = loadState_(); // Set<string> of message IDs

  log_('Search query: ' + SEARCH_QUERY);
  const threads = GmailApp.search(SEARCH_QUERY);
  log_(`Threads matched: ${threads.length}`);

  for (const thread of threads) {
  ╔═══════════════════════════════════╗
  ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
  ╚═══════════════════════════════════╝

      // Clean and normalize each message body; then join cohesively (no dash separator)
      const sorted = msgs.slice().sort((a,b) => a.getDate() - b.getDate());
  ╔═══════════════════════════════════╗
  ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
  ╚═══════════════════════════════════╝

      // Join as cohesive prose: a blank line between paragraphs, no extra lines, no dashes
      let combinedBody = parts.join('\n\n');
      combinedBody = condenseBlankLines_(combinedBody);

      log_('Combined body preview (first 250 chars): ' + combinedBody.slice(0,250));

      // Title from Gemini using the combined body (Gemini only called when class is mapped)
      const titleLLM = generateTitleWithGemini_(combinedBody);
      if (titleLLM) log_('Gemini title result: ' + titleLLM);
      else log_('Gemini generation failed; using deterministic fallback');

  ╔═══════════════════════════════════╗
  ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
  ╚═══════════════════════════════════╝

  }

  saveState_(state);
  log_('Processing complete. State saved.');
}

/** =============== ROUTING ===================== **/
// Accepts both “Jones' Math Class” and “Mrs. Smith's ...”
// Handles straight and curly apostrophes and optional s after apostrophe.
function extractClassFromSubjectFlexible_(subj) {
  if (!subj) return null;
  const re = /^New message from .*?[’']s?\s+(.+?)\s+class$/i;
  const m = subj.match(re);
  return m ? m[1].trim() : null;
}

/** =============== CLEANING ==================== **/
function cleanRemindBody_(text) {
  ╔═══════════════════════════════════╗
  ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
  ╚═══════════════════════════════════╝
}

// Reduce 3+ consecutive newlines to a single blank line
function condenseBlankLines_(s) {
  return s.replace(/\n{3,}/g, '\n\n').replace(/[ \t]+\n/g, '\n').trim();
}

/** =============== CAPS NORMALIZATION ========== **/
// Normalize only "shouting" lines (letters present, no lowercase letters) after
// temporarily masking URLs. Preserve URLs and restore only allow-listed acronyms.

function normalizeCaps_(text) {
  ╔═══════════════════════════════════╗
  ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
  ╚═══════════════════════════════════╝
}

// A line is shouting if it has at least one ASCII letter and zero lowercase letters.
function isShoutingLine_(s) {
  const hasLetter = /[A-Za-z]/.test(s);
  const hasLower  = /[a-z]/.test(s);
  return hasLetter && !hasLower;
}

// Mask URLs with stable tokens that survive lowercasing.
function maskUrls_(s) {
  const urlRe = /\bhttps?:\/\/[^\s)]+|\brmd\.me\/[^\s)]+/gi;
  const map = [];
  let idx = 0;
  const masked = s.replace(urlRe, m => {
    const token = `__URL${idx}__`;
    map.push({ token, value: m });
    idx += 1;
    return token;
  });
  return { masked, map };
}

// Restore masked URLs, case-insensitive on the token to survive any lowercasing.
function unmaskUrls_(s, map) {
  let out = s;
  for (const { token, value } of map) {
    const re = new RegExp(token.replace(/[-/\\^$*+?.()|[\]{}]/g, '\\$&'), 'gi');
    out = out.replace(re, value);
  }
  return out;
}

// Sentence-case shouting lines and restore a small allow-list of acronyms only.
function sentenceCaseWithAllowlist_(maskedLine, originalLine) {
  // Allow-list tuned for your context; extend as needed.
  const ACRONYMS = ['ID', 'GMS', 'GHS', 'PTO', 'NJ', 'USA', 'AM', 'PM', 'PDF', 'RSVP', 'TBD', 'TBA', 'FAQ', 'SMS', 'GPA'];

  // Lowercase entire line
  let s = maskedLine.toLowerCase();

  // Capitalize first character of the line
  s = s.replace(/^([ \t]*)([a-z])/, (m, ws, c) => ws + c.toUpperCase());

  // Capitalize after sentence enders (. ! ?) followed by space(s)
  s = s.replace(/([.!?]\s+)([a-z])/g, (m, pfx, c) => pfx + c.toUpperCase());

  // Tidy multiple spaces
  s = s.replace(/\s{2,}/g, ' ');

  // Restore allow-listed acronyms exactly
  for (const a of ACRONYMS) {
    const re = new RegExp(`\\b${a.toLowerCase()}\\b`, 'g');
    s = s.replace(re, a);
  }

  return s;
}

/** =============== TITLES: GEMINI ============== **/
function generateTitleWithGemini_(body) {
  ╔═══════════════════════════════════╗
  ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
  ╚═══════════════════════════════════╝

  const payload = {
    contents: [{role:"user", parts:[{text: prompt}]}],
    generationConfig: {temperature: 0.2, topP: 0.9, maxOutputTokens: 24}
  };

  for (let i = 0; i < GEMINI_MODELS.length; i++) {
    const model = GEMINI_MODELS[i];
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    } catch (e) {
      log_(`Gemini ${model} error: ${e}`);
    }
    log_(`Falling back to next model after ${model}`);
  }
  return null; // all models failed
}

function sanitizeTitle_(s) {
  if (!s) return '';
  let t = s.replace(/[\r\n]+/g, ' ')
           .replace(/^[“"'\s]+|[”"'\s]+$/g, '')
           .replace(/\s{2,}/g, ' ')
           .trim();
  t = t.replace(/^(title|headline|subject)\s*:\s*/i, '');
  if (!t) return '';
  if (t.length > TITLE_MAX) t = t.slice(0, TITLE_MAX - 1) + '…';
  return t;
}

// Deterministic fallback if all models fail
function deterministicFallbackTitle_(body) {
  const lines = body.split('\n').map(s => s.trim()).filter(Boolean);
  const informative = lines.find(l => /(due|deadline|meeting|practice|starts|today|tomorrow)/i.test(l))
                    || lines.find(l => /\d{1,2}\/\d{1,2}/.test(l))
                    || lines[0] || 'Update';
  let t = informative.replace(/\s+/g, ' ').trim();
  if (t.length > TITLE_MAX) t = t.slice(0, TITLE_MAX - 1) + '…';
  return t;
}

/** =============== WP BODY ===================== **/
function composeWpBody_(body, category, tags) {
  const tagLine = `[tags ${tags.join(',')}]`;
  const catLine = `[category ${category}]`;
  return `${body}\n\n${catLine}${tagLine}`;
}

/** =============== GMAIL HELPERS =============== **/
function threadHasLabel_(thread, label) {
  return thread.getLabels().some(l => l.getName() === label.getName());
}
function getOrCreateLabel_(name) {
  return GmailApp.getUserLabelByName(name) || GmailApp.createLabel(name);
}

/** =============== STATE ======================= **/
function loadState_() {
  const raw = PropertiesService.getScriptProperties().getProperty(STATE_KEY);
  const arr = raw ? JSON.parse(raw) : [];
  log_(`Loaded state entries: ${arr.length}`);
  return new Set(arr);
}
function saveState_(set) {
  const arr = Array.from(set).slice(-5000);
  PropertiesService.getScriptProperties().setProperty(STATE_KEY, JSON.stringify(arr));
  log_(`Saved state entries: ${arr.length}`);
}
