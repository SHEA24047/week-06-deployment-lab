# Debugging Guide
## Week 06 Deployment Lab - Production Troubleshooting

**Important:** Most deployment issues are configuration-related, not code-related. Follow this guide systematically.

---

## Quick Diagnostic Checklist

Before diving into specific issues, go through this checklist:

1. **Can you access the URL?**
   - [ ] Yes → Check browser console for errors → Route tests
   - [ ] No → Check WSGI configuration → Reload web app

2. **Is the server responding?**
   - [ ] Yes (200 status) → Check for runtime errors in logs
   - [ ] No (5xx status) → Check error logs immediately

3. **Is the error in your code or configuration?**
   - [ ] Reproduce locally first
   - [ ] Test route locally before assuming server issue
   - [ ] Check logs to pinpoint exact error

---

## Common Deployment Errors

### ❌ Error 1: "This site can't be reached" or "Connection refused"

**Symptoms:**
- Browser shows "This site can't be reached"
- Or "Connection refused" error
- URL doesn't respond at all

**Causes:**
- Web application not running
- Wrong URL format
- Web app hasn't finished reloading
- WSGI file prevent app from starting

**Diagnostic Steps:**

```bash
# 1. Check if web app is running
# In PythonAnywhere: Go to "Web" tab
# Look for status - should be "running" (green light)

# 2. Check reload status
# Should show "Last reload: just now" or recent time

# 3. Look at error log immediately
# Navigate to: Web > Logs > Web app error log
# Look for Python exceptions at the bottom
```

**Solutions:**

1. **If app is stopped:**
   - Go to PythonAnywhere "Web" tab
   - Click green "Reload" button
   - Wait 30 seconds
   - Try URL again

2. **If error log shows issues:**
   - See specific errors below
   - Fix locally first
   - Commit and push changes
   - Pull on PythonAnywhere
   - Reload again

3. **If still not working:**
   - Check WSGI file syntax: `python -c "import ast; ast.parse(open('wsgi_file.py').read())"`
   - Verify paths in WSGI file
   - Check virtual environment activation in WSGI imports

---

### ❌ Error 2: "Endpoint does not respond"

**Symptoms:**
- URL loads but shows "endpoint does not respond"
- Page loads but then hangs
- Timeout error after 30 seconds

**Causes:**
- WSGI configuration error (MOST COMMON)
- Virtual environment not activated in WSGI
- Incorrect file paths in WSGI
- Flask app not imported correctly

**WSGI File Verification:**

```python
# Check your WSGI file contains:
import sys
import os

project_home = '/home/yourusername/YOUR-REPO-NAME'
# ^ Must be ABSOLUTE path, not relative
# ^ Must be YOUR username
# ^ Must be YOUR repo name

activate_this = os.path.join(project_home, 'venv', 'bin', 'activate_this.py')
# ^ Path structure must match your exact setup

from app import app as application
# ^ MUST be named 'application'
# ^ Flask app must be in 'app.py'
```

**Debugging Steps:**

1. **Verify paths in WSGI file:**
   ```bash
   # In PythonAnywhere Bash console:
   cd /home/yourusername/YOUR-REPO-NAME
   ls -la app.py
   ls -la venv/bin/activate_this.py
   ```

2. **Test Flask import:**
   ```bash
   cd /home/yourusername/YOUR-REPO-NAME
   source venv/bin/activate
   python -c "from app import app; print('✓ Import successful')"
   ```

3. **Check WSGI file syntax:**
   ```bash
   python /var/www/yourusername_pythonanywhere_com_wsgi.py
   # Should not show any Python errors
   ```

**Solution:**
- Fix all paths in WSGI file
- Ensure `/` not `\` in paths
- Ensure variable is named `application`
- Click "Reload" button
- Wait 30 seconds
- Try URL again

---

### ❌ Error 3: "No module named 'flask'"

**Symptoms:**
- Error in logs: `ModuleNotFoundError: No module named 'flask'`
- Error in logs: `ImportError: No module named 'Flask'`

**Causes:**
- Virtual environment not activated
- Dependencies not installed
- Wrong Python version
- Virtual environment path incorrect in WSGI

**Solution:**

```bash
# In PythonAnywhere Bash console:

# 1. Navigate to project
cd /home/yourusername/YOUR-REPO-NAME

# 2. Activate virtual environment
source venv/bin/activate

# 3. Reinstall all dependencies
pip install -r requirements.txt

# 4. Verify Flask is installed
python -c "import Flask; print('✓ Flask installed')"

# 5. Verify from app imports
python -c "from app import app; print('✓ App imports successfully')"

# 6. Go back to PythonAnywhere and reload
```

**If that doesn't work:**
- Check WSGI file activates correct venv
- Check Python version matches (3.11)
- Regenerate venv if necessary

---

### ❌ Error 4: "ModuleNotFoundError: No module named 'app'"

**Symptoms:**
- Error in logs: `ModuleNotFoundError: No module named 'app'`
- Or: `No module named 'app'`

**Causes:**
- Project path not in Python's sys.path
- WSGI file project_home path incorrect
- app.py file missing or not in right location

**Solution:**

```bash
# 1. Verify app.py exists
ls -la /home/yourusername/YOUR-REPO-NAME/app.py
# Should show: app.py file exists

# 2. Check WSGI file has correct project path
# Edit WSGI file: /var/www/yourusername_pythonanywhere_com_wsgi.py
# Check: project_home = '/home/yourusername/YOUR-REPO-NAME'

# 3. Verify sys.path modification in WSGI:
sys.path.insert(0, project_home)
# ^ This line is CRITICAL

# 4. After fixing WSGI file, reload
```

---

### ❌ Error 5: "404 Not Found"

**Symptoms:**
- URL loads but shows "The requested URL was not found on this server"
- Custom 404 page shows (normal), but for routes that SHOULD exist

**Causes:**
- Route misspelled in URL
- Flask app not importing correctly
- Templates folder not found
- Route handler has error

**Diagnostic Steps:**

1. **Test locally first:**
   ```bash
   python app.py
   # Visit http://localhost:5000/about
   # Does it work locally?
   ```

2. **If works locally but not on server:**
   - Check error log for Python exceptions
   - Verify WSGI file correctly imports app
   - Verify app.py has correct routes defined

3. **If getting custom 404 page:**
   - This is actually correct behavior
   - Check URL spelling
   - Test simpler routes first like just "/"

---

### ❌ Error 6: CSS/Images/Static Files Not Loading

**Symptoms:**
- Page loads but looks broken
- CSS styles not applied
- Images show as broken
- Browser console shows 404 for CSS/images

**Causes:**
- Static file paths incorrect in HTML
- Static folder not uploaded
- Relative paths used instead of absolute

**Solution:**

```html
<!-- Check your HTML for absolute paths: -->
<!-- Wrong (relative path): -->
<link rel="stylesheet" href="style.css">

<!-- Better (from root): -->
<!-- But this app uses inline CSS in base.html -->
<!-- No separate static files needed for initial deployment -->

<!-- If using static files in future: -->
<!-- Wrong: -->
<link rel="stylesheet" href="../static/style.css">

<!-- Better: -->
<link rel="stylesheet" href="/static/style.css">
```

**Fix Steps:**
1. Check if static folder exists on server
2. Verify paths in HTML start with `/` (absolute)
3. Update Flask app if needed:
   ```python
   app = Flask(__name__, static_folder='static')
   ```
4. Restart web app

---

### ❌ Error 7: "Internal Server Error" (500)

**Symptoms:**
- Browser shows "Internal Server Error"
- Or blank page
- Error log shows Python exception

**Causes:**
- Python runtime error in your code
- Unhandled exception in route
- Database/file not found
- Syntax error in template

**Debugging Process:**

1. **Check error log immediately:**
   ```bash
   # PythonAnywhere > Web > Logs > Web app error log
   # Scroll to bottom - find latest error
   # Error message tells you exact problem
   ```

2. **Common 500 errors:**
   - `NameError: name 'X' is not defined` → Typo in variable name
   - `TypeError: missing required argument` → Function called incorrectly
   - `AttributeError: object has no attribute` → Trying to access non-existent property
   - `TemplateNotFound: X.html` → HTML template missing

3. **Reproduce locally:**
   ```bash
   python app.py
   # Visit same URL locally
   # Get actual error message
   # Fix the error
   ```

4. **Verify the fix:**
   ```bash
   # Test locally works
   # Commit changes
   # Push to Git
   # Pull on PythonAnywhere
   # Reload
   # Test again
   ```

---

### ❌ Error 8: "502 Bad Gateway"

**Symptoms:**
- Browser shows "502 Bad Gateway"
- Or "Bad Gateway"
- Usually after web app reload

**Causes:**
- Web application crashed
- WSGI file syntax error
- Python circular import
- Memory/resource issue

**Solution:**

1. **Check error logs:**
   ```bash
   # Look at error log right after 502 appears
   # Should show Python exception
   ```

2. **Check recent changes:**
   - Did you modify app.py recently?
   - Did you change WSGI file?
   - Any new imports added?

3. **Test WSGI file:**
   ```bash
   python /path/to/wsgi_file.py 2>&1
   # Should not show errors
   ```

4. **If recent code change:**
   - Revert to last known working version
   - Or fix the error locally and redeploy

---

## Production Debugging Workflow

### When You See an Error Live

**Follow this exact sequence:**

```
1. STOP - Don't reload yet
   ↓
2. OBSERVE - What does the user see?
   ↓
3. CAPTURE - Take screenshot/note exactly
   ↓
4. LOGS - Check error log immediately
   ↓
5. DIAGNOSE - What does the error tell you?
   ↓
6. LOCAL - Reproduce error locally
   ↓
7. FIX - Fix the error locally
   ↓
8. TEST - Test locally thoroughly
   ↓
9. COMMIT - git add . && git commit -m "Fix: ..."
   ↓
10. PUSH - git push origin main
   ↓
11. PULL - Pull on PythonAnywhere
   ↓
12. RELOAD - Reload web application
   ↓
13. VERIFY - Test the fix live
```

---

## Log Examination Guide

### Accessing Logs

**In PythonAnywhere:**
1. Click "Web" in top menu
2. Scroll to "Logs" section
3. Available logs:
   - Web app error log (Python errors)
   - Web app access log (HTTP requests)
   - Server log (System errors)

### Reading Error Logs

**Typical error log entry:**
```
Traceback (most recent call last):
  File "/path/to/app.py", line 45, in my_route
    result = some_function()
  File "/path/to/app.py", line 52, in some_function
    return data['key']
KeyError: 'key'
```

**What to look for:**
- Last line = actual error (KeyError, NameError, etc.)
- Lines above = where error occurred (file and line number)
- File path tells you which file needs fixing

### Reading Access Logs

**Format:** `user -- [date] "METHOD /route HTTP/1.1" STATUS_CODE`

**Example:**
```
yourusername -- 30/Mar/2026 10:30:45 "GET / HTTP/1.1" 200
yourusername -- 30/Mar/2026 10:30:46 "GET /api/health HTTP/1.1" 500
yourusername -- 30/Mar/2026 10:30:47 "GET /about HTTP/1.1" 200
```

**Status codes:**
- 200 = Success
- 404 = Not Found (correct 404 page served)
- 500 = Internal Server Error (Python exception)
- 502 = Bad Gateway (server crashed)

---

## Testing Checklist

### Pre-Deployment Local Testing

- [ ] `python app.py` starts without errors
- [ ] Homepage loads at `http://localhost:5000/`
- [ ] `/about` route works
- [ ] `/tasks` route works
- [ ] `/status` endpoint returns JSON
- [ ] `/api/health` endpoint works
- [ ] Nonexistent route shows 404 page
- [ ] All styles display correctly
- [ ] No errors in terminal

### Post-Deployment Verification

- [ ] HTTPS URL loads (security)
- [ ] Homepage displays correctly
- [ ] All routes respond with correct status
- [ ] Forms submit without errors
- [ ] No JavaScript errors in console
- [ ] Error log is empty
- [ ] Each team member has tested

### During Development (Before Each Deployment)

- [ ] Test new code locally first
- [ ] Run through all routes
- [ ] Check error messages
- [ ] Verify no debugging code remains
- [ ] Commit only working code
- [ ] Test after deploying

---

## Quick Reference: Common Solutions

| Error | Solution |
|-------|----------|
| Can't access URL | Check web app is running, reload if not |
| "endpoint does not respond" | Check WSGI file paths and variable name |
| "No module named 'flask'" | Activate venv and reinstall requirements |
| "No module named 'app'" | Check project_home path in WSGI file |
| 404 on existing route | Verify WSGI imports app correctly |
| CSS not loading | Ensure Flask app is running (app static serving works) |
| 500 error | Check error log for Python exception |
| 502 error | Check error log and test WSGI file syntax |

---

## Prevention Tips

**To avoid most errors:**

1. **Always test locally first**
   - Run Flask app locally
   - Test the exact route you're changing
   - Check error messages carefully

2. **Keep WSGI file correct**
   - Double-check paths after any changes
   - Never use relative paths
   - Always use absolute paths from `/home/username/`

3. **Use version control**
   - Commit working code only
   - Easy to revert if something breaks
   - Always push before deploying

4. **Check logs regularly**
   - After reload, check error log
   - After any change, verify no new errors
   - Get team into habit of checking logs

5. **Document your setup**
   - Write down exact paths
   - Document team's deployment process
   - Keep this debugging guide handy

---

## When All Else Fails

1. **Revert to last known working version:**
   ```bash
   git revert HEAD
   git push
   # Pull on PythonAnywhere
   # Reload
   ```

2. **Start with a clean virtual environment:**
   ```bash
   # Backup current venv
   mv venv venv.backup
   
   # Create new
   python3.11 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Ask for help:**
   - Check PythonAnywhere help: https://www.pythonanywhere.com/help/
   - Flask docs: https://flask.palletsprojects.com/
   - Show team member the exact error log entry

---

## Key Principle

**Remember:** `Error logs are your friend. They contain the exact information you need to fix the problem.`

Always check error logs FIRST. They tell you exactly what's wrong and where.

---

**Last Updated:** March 30, 2026  
**Status:** Complete and ready for deployment
