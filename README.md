# Task4-Keylogger

This is a **safe and ethical** keyboard input logger created as part of a cybersecurity internship project (Task 04).

## Features
- **Safe by Design:** This program does *not* use any system-wide keylogging libraries. It will not capture keystrokes in other applications or in the background.
- **Ethical:** The program explicitly asks for user consent before beginning to log any input.
- **Terminal Only:** It only logs what the user explicitly types into this specific terminal window running the script.
- **Appends Logs:** It safely appends logged strokes with timestamps to `keylog.txt` without overwriting previous sessions.

## Project Structure
- `keylogger.py` - The main Python script.
- `keylog.txt` - Generated automatically during runtime to store the logged data.
- `README.md` - Proper disclosure and documentation.
- `requirements.txt` - Python package requirements (none, effectively).

## Usage Instructions
1. Navigate to the `Task4-Keylogger` folder in your terminal.
2. Run the script using Python:
   ```bash
   python keylogger.py
   ```
3. Type `y` or `yes` when prompted for consent.
4. Type your input into the prompt. The text typed will be timestamped, saved to `keylog.txt`, and displayed on the screen.
5. To stop logging and exit, simply type `exit`.

## Output Example
```text
[12:01:10] User typed: hello
[12:01:15] User typed: password123
```
