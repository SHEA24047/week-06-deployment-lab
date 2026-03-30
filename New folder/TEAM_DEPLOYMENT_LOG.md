# Team Deployment Log
## Week 06 Lab: Developing Deployment Capability

**Team Name:** [group a capstone]  
**Lab Date:** March 30, 2026  
**Project:** Week 06 Deployment Lab Flask Application

---

## Team Member Assignments

| Member | Name | Role | Status |
|--------|------|------|--------|
| 1 | | Local Testing Lead | □ Completed |
| 2 | | Repository Manager | □ Completed |
| 3 | | PythonAnywhere Admin | □ Completed |
| 4 | | WSGI Configuration | □ Completed |
| 5 | | Verification Lead | □ Completed |

---

## Deployment Process Log

### Pre-Deployment Phase

**Date:** ___________

#### Local Testing (Member: _________)
- [ ] Application runs locally without errors
- [ ] Homepage loads successfully
- [ ] At least 3 routes verified
- [ ] Error pages tested (404, 500)
- [ ] API endpoints responding correctly
- **Notes:** _____________________________________________________________

#### Repository Cleaning (Member: _________)
- [ ] Removed `__pycache__/` directories
- [ ] Removed `.pyc` files
- [ ] Removed virtual environment folder
- [ ] Reviewed `.gitignore` is complete
- [ ] Verified `requirements.txt` is current
- [ ] Project structure organized
- **Notes:** _____________________________________________________________

#### Git Commit (Member: _________)
- [ ] All changes added to staging
- [ ] Committed with descriptive message
- [ ] No uncommitted changes remain
- **Commit Message:** _____________________________________________________

---

## Initial Deployment to PythonAnywhere

**Date:** ___________  
**PythonAnywhere URL:** https://________________________________.pythonanywhere.com

### Step-by-Step Execution

#### 1. PythonAnywhere Account Setup (Member: _________)
- [ ] Account created
- [ ] Email verified
- [ ] Plan selected (Free/Paid)
- [ ] Password secure
- **Account Username:** _________________________________

#### 2. Web Application Creation (Member: _________)
- [ ] Web app created
- [ ] Flask framework selected
- [ ] Python 3.11 selected
- [ ] Domain name confirmed
- **Domain:** _________________________________

#### 3. Repository Upload (Member: _________)
- [ ] Files uploaded/cloned successfully
- [ ] Directory structure verified
- [ ] All templates present
- [ ] All static files present
- **Project Path:** /home/________________/YOUR-REPO-NAME

#### 4. Virtual Environment & Dependencies (Member: _________)
- [ ] Virtual environment created
- [ ] `pip install -r requirements.txt` successful
- [ ] No dependency errors
- [ ] All packages installed correctly
- **Install Date/Time:** _________________________________

#### 5. WSGI Configuration (Member: _________)
- [ ] WSGI file located and opened
- [ ] File content updated with correct paths
- [ ] Virtual environment path correct
- [ ] App imported as `application`
- [ ] No syntax errors
- **Configured By:** _________________________________

#### 6. Web Application Reload (Member: _________)
- [ ] Web app reloaded (green button clicked)
- [ ] Reload completed successfully
- [ ] Waited 30+ seconds for activation
- [ ] No error messages shown
- **Reload Date/Time:** _________________________________

---

## Post-Deployment Verification

**Date:** ___________  
**Verification Lead:** _________________________________

### Route Testing

| Route | Status | Notes | Verified By |
|-------|--------|-------|-------------|
| `/` | ✓ ✗ | | |
| `/about` | ✓ ✗ | | |
| `/tasks` | ✓ ✗ | | |
| `/status` | ✓ ✗ | | |
| `/api/health` | ✓ ✗ | | |
| `/nonexistent` (404) | ✓ ✗ | | |

### Log Review

**Date:** _____________

#### Web App Error Log Review (Member: _________)
- [ ] Log file accessed
- [ ] No Python exceptions found
- [ ] No import errors
- [ ] No configuration errors
- [ ] Response times acceptable

**Errors Found:** (if any)
```
_________________________________________________________________
_________________________________________________________________
_________________________________________________________________
```

#### Server Log Review (Member: _________)
- [ ] HTTP access log checked
- [ ] Status codes verified (200, 404, etc.)
- [ ] Response times reasonable
- [ ] No 500 internal server errors

**Key Observations:**
_________________________________________________________________

---

## Deployment Iteration Exercises

### Iteration 1: Initial Deployment ✓
**Date:** ___________  
**Status:** ✓ Completed

**Accomplishments:**
- [x] Application deployed
- [x] All routes accessible
- [x] No errors in logs
- [x] Team verified deployment

**Team Members Involved:** _________________________________________________

---

### Iteration 2: Add New Route
**Date:** ___________  
**Status:** □ Not Started / ◐ In Progress / ✓ Completed

**Changes Made:**
- [ ] New route `/dashboard` created
- [ ] Template created and styled
- [ ] Code committed and pushed
- [ ] Changes deployed

**Deployment Steps Taken:**
1. ______________________________________________________________________
2. ______________________________________________________________________
3. ______________________________________________________________________

**Verification:**
- [ ] Route responds with 200 status
- [ ] Page renders correctly
- [ ] No errors in logs

**Team Member Assigned:** _________________________________

---

### Iteration 3: Template Modification
**Date:** ___________  
**Status:** □ Not Started / ◐ In Progress / ✓ Completed

**Changes Made:**
- [ ] Homepage updated with new content
- [ ] CSS styling enhanced
- [ ] Navigation improved
- [ ] Changes committed

**Redeployment Process:**
- [ ] Changes pushed to repository
- [ ] Changes pulled on PythonAnywhere
- [ ] Web app reloaded
- [ ] Changes verified live

**Live Verification:** _________________________________________________

**Team Member Assigned:** _________________________________

---

### Iteration 4: Debug & Fix Cycle
**Date:** ___________  
**Status:** □ Not Started / ◐ In Progress / ✓ Completed

**Intentional Issue Introduced:**
- [ ] Bug: _________________________________________________________________

**Issue Detection:**
- [ ] Reproduced locally
- [ ] Found in logs
- [ ] Identified root cause

**Root Cause:** __________________________________________________________________

**Fix Applied:**
- [ ] Code corrected
- [ ] Tested locally
- [ ] Committed and pushed
- [ ] Redeployed

**Verification:**
- [ ] Bug no longer appears
- [ ] Error logs clear
- [ ] All routes still working

**Team Member Assigned:** _________________________________

---

### Iteration 5: Feature Enhancement
**Date:** ___________  
**Status:** □ Not Started / ◐ In Progress / ✓ Completed

**Feature Added:**
- [ ] Enhancement: _________________________________________________________________

**Implementation:**
- [ ] Code written and tested locally
- [ ] Changes committed
- [ ] Deployed to production

**Testing Results:**
- [ ] Feature works as expected
- [ ] No errors introduced
- [ ] Performance acceptable

**Team Member Assigned:** _________________________________

---

## Team Knowledge Verification

All team members must complete this checklist to verify deployment understanding:

### Member 1: _______________________________
- [ ] Can explain what WSGI is and its purpose
- [ ] Can identify correct paths in WSGI configuration
- [ ] Can troubleshoot "endpoint does not respond" errors
- [ ] Can access and interpret server logs
- [ ] Can perform a complete independent redeployment
- [ ] Can explain deployment workflow to others

**Date Verified:** _______________

### Member 2: _______________________________
- [ ] Can explain what WSGI is and its purpose
- [ ] Can identify correct paths in WSGI configuration
- [ ] Can troubleshoot "endpoint does not respond" errors
- [ ] Can access and interpret server logs
- [ ] Can perform a complete independent redeployment
- [ ] Can explain deployment workflow to others

**Date Verified:** _______________

### Member 3: _______________________________
- [ ] Can explain what WSGI is and its purpose
- [ ] Can identify correct paths in WSGI configuration
- [ ] Can troubleshoot "endpoint does not respond" errors
- [ ] Can access and interpret server logs
- [ ] Can perform a complete independent redeployment
- [ ] Can explain deployment workflow to others

**Date Verified:** _______________

### Member 4: _______________________________
- [ ] Can explain what WSGI is and its purpose
- [ ] Can identify correct paths in WSGI configuration
- [ ] Can troubleshoot "endpoint does not respond" errors
- [ ] Can access and interpret server logs
- [ ] Can perform a complete independent redeployment
- [ ] Can explain deployment workflow to others

**Date Verified:** _______________

### Member 5: _______________________________
- [ ] Can explain what WSGI is and its purpose
- [ ] Can identify correct paths in WSGI configuration
- [ ] Can troubleshoot "endpoint does not respond" errors
- [ ] Can access and interpret server logs
- [ ] Can perform a complete independent redeployment
- [ ] Can explain deployment workflow to others

**Date Verified:** _______________

---

## Common Issues Encountered & Solutions

### Issue 1
**Problem:** _________________________________________________________________  
**Detection:** When ________________________________________________________________  
**Solution Applied:** _________________________________________________________________  
**Result:** ✓ Resolved / ✗ Pending  
**Team Member:** _________________________________

### Issue 2
**Problem:** _________________________________________________________________  
**Detection:** When ________________________________________________________________  
**Solution Applied:** _________________________________________________________________  
**Result:** ✓ Resolved / ✗ Pending  
**Team Member:** _________________________________

### Issue 3
**Problem:** _________________________________________________________________  
**Detection:** When ________________________________________________________________  
**Solution Applied:** _________________________________________________________________  
**Result:** ✓ Resolved / ✗ Pending  
**Team Member:** _________________________________

---

## Final Submission Checklist

### Evidence of Deployment
- [ ] Live system is accessible
- [ ] URL: ___________________________________________________________________
- [ ] All routes respond correctly
- [ ] No errors in production logs

### Evidence of Iteration
- [ ] At least 3 complete iterations performed
- [ ] Changes successfully deployed multiple times
- [ ] Team performed independent redeployments
- [ ] Notes documented for each iteration

### Evidence of Team Involvement
- [ ] All team members performed at least one deployment step
- [ ] Each member accessed production logs
- [ ] Each member can explain deployment process
- [ ] Knowledge verification completed for all members

### Documentation Complete
- [ ] README.md reviewed and accurate
- [ ] DEPLOYMENT_PLAYBOOK.md completed
- [ ] This log filled out completely
- [ ] Git repository clean and committed

---

## Key Learnings

### What Worked Well
1. _________________________________________________________________
2. _________________________________________________________________
3. _________________________________________________________________

### Challenges Encountered
1. _________________________________________________________________
2. _________________________________________________________________
3. _________________________________________________________________

### Improvements for Next Time
1. _________________________________________________________________
2. _________________________________________________________________
3. _________________________________________________________________

---

## Final Sign-Off

### Team Lead Approval
**Name:** _______________________________  
**Date:** _______________  
**Signature:** _______________________________

### Instructor/Supervisor Approval
**Name:** _______________________________  
**Date:** _______________  
**Signature:** _______________________________

---

**Log Status:** ◐ In Progress / ✓ Complete  
**Last Updated:** _______________  
**Next Review Date:** _______________
