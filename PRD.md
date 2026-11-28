# Product Requirements Document

## Text Summary Generator

| Field            | Value                    |
| ---------------- | ------------------------ |
| Product name     | Text Summary Generator   |
| Document version | 1.0                      |
| Status           | Draft for implementation |
| Platform         | Web application          |
| Primary stack    | Python, Flask, Groq      |
| Document date    | November 25, 2026        |

---

## 1. Purpose

Text Summary Generator is a simple, efficient web application that turns a plain-text document into a shorter summary and shows both versions side by side. A person can supply text by dragging a file onto the page, choosing a file from their computer, or pasting text into a box. The product accepts only `.txt` files for file-based input.

This document defines the product behavior, user experience, backend responsibilities, and acceptance criteria needed to build the first release.

---

## 2. Problem

Long plain-text documents are slow to scan. People who need the gist of notes, articles, transcripts, or reports often copy the whole file into a separate tool, lose the original context, or have no quick way to compare what was cut. Existing summarizers frequently require accounts, accept many file types without clear limits, or hide the source text once a summary is produced.

Text Summary Generator solves a narrow version of that problem: one page, three ways to provide `.txt` content, and a clear comparison of the original and the summary.

---

## 3. Goals

1. Let a user submit plain text in under a few seconds using drag and drop, a file picker, or paste.
2. Reject anything that is not a `.txt` file before summarization starts.
3. Produce a readable summary of the submitted text.
4. Display the original text and the summary side by side so the user can compare them without leaving the page.
5. Keep the interface understandable on a first visit, with no account required.
6. Keep the backend strict about input, predictable about errors, and safe under ordinary misuse (oversized files, empty text, wrong types).

## 4. Non-goals

The first release does not include:

- User accounts, login, or saved history
- Formats other than `.txt` (PDF, DOCX, HTML, images, Markdown as a distinct type)
- Editing the summary in place and re-saving it as a new document store
- Multi-document batch upload
- Real-time collaborative editing
- Payments, quotas tied to identity, or an admin console
- Mobile-native apps
- Training or fine-tuning a custom language model inside this project

---

## 5. Users

### Primary user

A student, researcher, or general reader who has a `.txt` file or a block of copied text and wants a shorter version they can check against the source.

They are not expected to know how summarization works. They should be able to complete the task from the labels and buttons on the page.

### Secondary user

An instructor or reviewer evaluating whether the application meets the stated product requirements: multiple input methods, `.txt` only, side-by-side output, a usable interface, and a reliable backend.

---

## 6. User stories

1. As a user, I can drag a `.txt` file onto the page so I do not have to hunt through menus.
2. As a user, I can click a file control and choose a `.txt` file from my computer.
3. As a user, I can paste text into a box and submit it without creating a file.
4. As a user, I see a clear message if I try to use a file that is not `.txt`.
5. As a user, I see the original text and the summary next to each other after a successful request.
6. As a user, I can tell which panel is the source and which is the summary.
7. As a user, I can start over with new text without reloading the whole site manually.
8. As a user, I see a loading state while the summary is being created so I know the app is working.
9. As a user, I see a specific, plain-language error if the file is empty, too large, or unreadable.
10. As a user, I can copy the summary so I can use it elsewhere.

---

## 7. Experience overview

### 7.1 Page structure

A single primary page is enough for the first release.

1. **Header.** Product name, one-sentence description, and a short note that only `.txt` files are accepted.
2. **Input region.** Three equivalent ways to provide text, presented together so none feels hidden:
   - Drag-and-drop zone
   - File picker button (`accept=".txt"`)
   - Paste textarea with its own submit action
3. **Status region.** Idle, validating, summarizing, success, or error. Errors stay next to the action that caused them.
4. **Result region.** A two-column layout:
   - Left: Original text
   - Right: Summarized text
5. **Actions on the result.** Copy summary, and clear / start over.

On narrow screens the two columns stack vertically, original first, summary second. The comparison must remain obvious. Side by side is the default from typical laptop widths upward (about 900px and wider).

### 7.2 Input rules the user can see

- Helper text states: “Plain text only. `.txt` files up to 1 MB.”
- The drag zone highlights when a file is dragged over it.
- After a valid file is chosen or dropped, the file name and size appear before or as the request is sent.
- Paste and file input are alternative sources for one submission, not a combined document. Submitting one source replaces any previous result.
- If both a selected file and pasted text are present, the control the user just activated wins.

### 7.3 Visual tone

The interface should feel calm and readable:

- High contrast body text
- A clear visual separation between the two result panels
- Labels that say “Original” and “Summary,” not icons alone
- No account wall, no marketing interstitial, and no extra steps between submit and result
- Keyboard access for the file button, paste area, submit, copy, and clear actions
- Visible focus states

### 7.4 Empty, loading, and error states

| State | What the user sees |
| --- | --- |
| Initial | Input options and a short explanation. Result area is empty or shows a prompt such as “Your text and summary will appear here.” |
| File hovering | Drop zone border and background change. |
| Invalid type | “Only .txt files are allowed.” The file is not uploaded for summarization. |
| Empty input | “Add some text to summarize.” |
| Too short | “Enter at least 20 characters so there is enough text to summarize.” |
| Too large | “This file is larger than 1 MB. Choose a smaller .txt file.” |
| Unreadable text | “This file could not be read as plain text.” |
| Working | Submit controls disabled, with “Summarizing…” |
| Success | Both panels filled. Summary panel is scrolled to the top. |
| Server failure | “Something went wrong while summarizing. Try again.” |

---

## 8. Functional requirements

### 8.1 Provide text

**FR-1. Drag and drop.** The page accepts a single file dropped on the drop zone. A valid `.txt` file is read and submitted for summarization.

**FR-2. File upload.** A native file input lets the user select one file. The control advertises `.txt` via the `accept` attribute. Selection of a valid file starts the same flow as drop.

**FR-3. Copy and paste.** A textarea accepts pasted or typed text. A submit button sends that text. Pressing the button with valid text starts summarization.

**FR-4. Single file.** The first release processes one file or one paste at a time. Dropping or selecting multiple files shows: “Please add one .txt file at a time.”

### 8.2 Allow only `.txt`

**FR-5. Extension check.** File name must end in `.txt`, case-insensitive (`.TXT` is allowed).

**FR-6. Browser and server checks.** The browser checks type and size before the request when it can. The server repeats every check. A client check is never the only gate.

**FR-7. Content sniffing.** The server rejects files whose contents are clearly not text (null bytes, or a binary signature). A `.txt` extension alone is not sufficient.

**FR-8. Paste path.** Pasted text has no filename. It is treated as plain text and is still subject to length limits. It is not subject to the file-extension rule.

**FR-9. No other formats.** PDF, DOCX, RTF, images, and extensionless files are rejected with the `.txt` error. The app does not convert them.

### 8.3 Summarize

**FR-10. Summary request.** Valid text is sent to the backend. The backend returns a summary string plus the normalized original text.

**FR-11. Summary quality bar.** The summary must be:

- Shorter than the source in almost all cases (target about 20–30% of the source word count, with a floor so very short inputs still return a coherent sentence or two)
- Written in the same language as the source when the summarizer can detect it; English is the supported language for quality expectations in v1
- Free of invented facts that are not supported by the source, to the extent the chosen method allows
- Returned as plain text, with paragraph breaks preserved when the summary has more than one paragraph

**FR-12. AI powered.** The release must work with an external API. The API will provide the web application with the summarizing power of a LLM. This will be done via Groq.

**FR-13. Short input.** Text under 20 characters is rejected. Text that is valid but already very short (under about 40 words) may be returned with a light reduction or with a note in the response that the source was too short for a substantial cut. The UI still shows both panels.

**FR-14. Normalization.** The server strips a leading UTF-8 BOM, normalizes newlines to `\n`, and trims leading and trailing whitespace before counting length and summarizing. The original panel shows this normalized text so both sides match what was summarized.

### 8.4 Present results

**FR-15. Side-by-side view.** After success, the original and the summary are visible at the same time in two labeled panels.

**FR-16. Readability.** Both panels scroll independently when content is long. Words wrap. The layout does not stretch a single line off the screen.

**FR-17. Copy.** A “Copy summary” control writes the summary to the clipboard and briefly confirms “Copied.”

**FR-18. Reset.** “Start over” clears the file selection, textarea, status, and both panels, and returns focus to the input area.

**FR-19. Repeat use.** A new submission replaces the previous result. The page does not stack multiple summaries.

### 8.5 Backend behavior

**FR-20. One summarize endpoint.** `POST /api/summarize` accepts either:

- `multipart/form-data` with a single file field named `file`, or
- `application/json` or form field `text` containing the pasted string

**FR-21. Validation order.** The server checks presence, file extension, declared size, actual size, binary content, decoded text, and minimum length before it calls the summarizer.

**FR-22. Structured errors.** Failures return JSON with a stable `error.code` and a `error.message` suitable to show to the user. They do not return stack traces.

**FR-23. Success payload.** Success returns HTTP 200 and:

```json
{
  "original": "normalized source text",
  "summary": "summary text",
  "stats": {
    "original_words": 820,
    "summary_words": 210,
    "reduction_percent": 74
  }
}
```

**FR-24. Size limit.** Maximum file size and maximum pasted text size are 1 MB (1,048,576 bytes) of decoded text. Requests above the limit are rejected with HTTP 413.

**FR-25. Character decoding.** Files are decoded as UTF-8. Invalid UTF-8 is rejected. The server does not guess legacy encodings in v1.

**FR-26. No persistence.** Source text and summaries are not written to a database or to disk. They exist only for the duration of the request and the current page view.

**FR-27. Health check.** `GET /health` returns HTTP 200 and `{ "status": "ok" }` so the process can be checked without submitting text.

**FR-28. Page route.** `GET /` returns the single-page interface.

---

## 9. Non-functional requirements

| ID     | Requirement                                                                                                                         |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------- |
| NFR-1  | A typical 5,000-word `.txt` file returns a summary in under 3 seconds on a local development machine, excluding the user’s network. |
| NFR-2  | The page is usable with keyboard only.                                                                                              |
| NFR-3  | Text and controls meet WCAG 2.2 AA contrast for the default theme.                                                                  |
| NFR-4  | The server uses the Flask development server only for local development. Production notes specify a WSGI server such as Gunicorn.   |
| NFR-5  | Dependencies are pinned in `requirements.txt`.                                                                                      |
| NFR-6  | Secrets come from environment variables and are never committed.                                                                    |
| NFR-7  | The app does not log full document bodies. Logs may include status code, latency, byte size, and error code.                        |
| NFR-8  | Concurrent requests are safe. Summarization must not rely on process-global mutable buffers for user text.                          |
| NFR-9  | The UI remains understandable at 200% browser zoom.                                                                                 |
| NFR-10 | Supported browsers: current Chrome, Firefox, Safari, and Edge.                                                                      |

---

## 10. Technical design

### 10.1 Suggested layout

```text
capstoneProject/
  app/
    __init__.py          # app factory
    routes.py            # page + /api/summarize + /health
    summarizer.py        # extractive summary
    validation.py        # extension, size, encoding, length
    static/
      css/styles.css
      index.html
      js/app.js
  tests/
    test_validation.py
    test_summarizer.py
    test_routes.py
  requirements.txt
  README.md
  PRD.md
```

### 10.2 Stack

- Python 3.11 or newer
- Flask for routing, templates, and request handling
- Groq for API key and LLM
- Server-rendered shell (`index.html`) plus a small script that calls `POST /api/summarize`
- No database
- Standard library plus a minimal set of packages. Extractive summarization should not require a network call.

### 10.3 Request flow

```mermaid
flowchart LR
  user[User] --> ui[Browser UI]
  ui -->|drop or file or paste| validateClient[Client checks]
  validateClient -->|invalid| message[Inline error]
  validateClient -->|valid| api["POST /api/summarize"]
  api --> validateServer[Server validation]
  validateServer -->|invalid| errorJson[JSON error]
  validateServer -->|valid| summarize[Extractive summarizer]
  summarize --> ok[JSON original plus summary]
  ok --> panels[Side-by-side panels]
  errorJson --> message
```

### 10.4 API errors

| HTTP | `error.code` | When |
| --- | --- | --- |
| 400 | `missing_input` | No file and no text |
| 400 | `invalid_type` | Extension is not `.txt` |
| 400 | `multiple_files` | More than one file part |
| 400 | `empty_text` | Text is empty after trim |
| 400 | `text_too_short` | Fewer than 20 characters |
| 400 | `not_plain_text` | Null bytes or undecodable UTF-8 |
| 413 | `payload_too_large` | Over 1 MB |
| 500 | `summary_failed` | Unexpected summarizer error |

Example:

```json
{
  "error": {
    "code": "invalid_type",
    "message": "Only .txt files are allowed."
  }
}
```

### 10.5 Security and robustness

- Limit request body size in Flask (`MAX_CONTENT_LENGTH`) as well as in application checks.
- Do not execute file contents. Text is data, never passed to a shell or template as code.
- Escape all rendered text in HTML. Prefer inserting results with `textContent` in the browser, not `innerHTML`.
- Accept only the expected field names (`file`, `text`).
- Return generic messages for unexpected exceptions.
- Set a simple Content-Security-Policy that allows only same-origin scripts and styles for this app.
- CSRF risk is limited because there is no session or authenticated action. If cookies or sessions are added later, CSRF protection becomes required before that ships.

---

## 11. Content and copy

| Element          | Copy                                                                                                       |
| ---------------- | ---------------------------------------------------------------------------------------------------------- |
| Title            | Text Summary Generator                                                                                     |
| Subtitle         | Drag and drop a .txt file, upload one, or paste text. See the original and a shorter version side by side. |
| Drop zone        | Drop a .txt file here                                                                                      |
| File button      | Choose .txt file                                                                                           |
| Paste label      | Or paste text                                                                                              |
| Paste button     | Summarize text                                                                                             |
| Original heading | Original                                                                                                   |
| Summary heading  | Summary                                                                                                    |
| Copy button      | Copy summary                                                                                               |
| Reset button     | Start over                                                                                                 |
| Type error       | Only .txt files are allowed.                                                                               |
| Empty error      | Add some text to summarize.                                                                                |

---

## 12. Analytics and success

No third-party analytics in v1. Success for the release is measured by acceptance tests and a short manual pass.

### Release success criteria

1. A reviewer can complete all three input methods on the first try.
2. A non-`.txt` file never produces a summary.
3. Original and summary are both visible after success on a desktop-width window.
4. Empty, oversized, and binary files each produce the documented message and no stack trace.
5. Refreshing the page leaves no saved documents behind.
6. Automated tests cover validation, the summarizer’s “shorter than source” property, and the API status codes.

---

## 13. Acceptance criteria

### Input

- [ ] Dragging a valid `.txt` file onto the drop zone produces a summary.
- [ ] Choosing a valid `.txt` file from the picker produces a summary.
- [ ] Pasting text and submitting produces a summary.
- [ ] Dropping a `.pdf`, `.docx`, `.md`, or extensionless file shows “Only .txt files are allowed.” and does not call the summarizer.
- [ ] A file renamed to `.txt` but containing binary data is rejected by the server.
- [ ] A second submission replaces the previous pair of panels.

### Output

- [ ] Original and summary appear in labeled panels side by side at viewport widths of 900px and above.
- [ ] Below that width, the panels stack with the original first.
- [ ] Each panel scrolls on its own when the text is long.
- [ ] Word counts (or reduction percent) are visible near the summary.
- [ ] Copy summary places the summary on the clipboard.
- [ ] Start over clears inputs and results.

### Backend

- [ ] `POST /api/summarize` enforces type, size, encoding, and minimum length even if the browser check is bypassed.
- [ ] Bodies over 1 MB receive HTTP 413.
- [ ] Error responses match the code table in this PRD.
- [ ] Document text is not written to the database or to a project data folder. There is no database.
- [ ] `GET /health` returns ok.
- [ ] Tests run with `pytest` and pass locally.

### Interface quality

- [ ] Every control has a visible label.
- [ ] Submit is disabled while a request is in flight, and a summarizing message is shown.
- [ ] Errors are text, not color alone.
- [ ] The page works in current Chrome, Firefox, and Safari for the three input paths.

---

## 14. Test plan

### Automated

- Validation: extension case, missing input, empty string, short string, oversize bytes, UTF-8 BOM, invalid UTF-8, null byte.
- Summarizer: multi-sentence input returns fewer words than the source; sentence order is preserved; empty result is impossible for valid input; very short input does not crash.
- Routes: multipart `.txt` success, JSON paste success, wrong extension 400, health 200.

### Manual

1. Drop a sample `.txt` of a few paragraphs. Confirm side-by-side text and a shorter right panel.
2. Upload the same file with the picker.
3. Paste the same text. Confirm the result is equivalent.
4. Try `.png` and `.pdf`.
5. Try an empty `.txt`.
6. Narrow the window and confirm stacking.
7. Use keyboard only: tab to Choose file, tab to the textarea, submit, copy, start over.
8. Confirm the server log does not print the document.

---

## 15. Milestones

| Milestone         | Outcome                                                                                                |
| ----------------- | ------------------------------------------------------------------------------------------------------ |
| M1. Skeleton      | Flask app serves `/` and `/health`. Static page shows all three input methods and empty result panels. |
| M2. Validation    | Client and server reject bad type, empty text, and oversize input with the specified messages.         |
| M3. Summary       | LLM summarizer and `POST /api/summarize` return original, summary, and stats.                          |
| M4. Comparison UI | Side-by-side panels, loading state, copy, and reset.                                                   |
| M5. Hardening     | Tests, size limits, safe rendering, README run instructions.                                           |

---

## 16. Assumptions

1. English text is the quality target. Other languages may pass through the extractive method with weaker sentence scores because the stopword list is English.
2. One megabyte is enough for essays, articles, and notes and small enough to keep requests cheap.
3. LLM summaries are acceptable for v1 because they have advanced generating capabilities.
4. No login is required by the assignment or the product description.
5. The application is a course-scale web app, deployed locally first.

## 17. Open decisions

These do not block M1–M4. Defaults are listed so implementation can proceed.

| Decision       | Default for v1            |
| -------------- | ------------------------- |
| Summary length | About 25% of source words |
| Maximum upload | 1 MB                      |
| Minimum input  | 20 characters             |
| Storage        | None                      |
|                |                           |

---

## 18. Future considerations

Out of scope now, reasonable later:

- Adjustable summary length
- Download summary
- Optional abstractive provider behind aDark theme
- Remembering the last summary in `sessionStorage` only, still with no server storage

---

## 19. Glossary

| Term      | Meaning                                            |
| --------- | -------------------------------------------------- |
| Original  | The normalized text that was summarized            |
| Summary   | The shorter text returned by the server            |
|           |                                                    |
| Drop zone | The page region that accepts a dragged `.txt` file |
