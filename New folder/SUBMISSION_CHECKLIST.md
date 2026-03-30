# Week 06 Lab Submission Checklist
## Complete All Items for Full Lab Credit

**Lab Name:** Week 06 - Developing Deployment Capability  
**Team Name:** _________________________________________________  
**Submission Date:** _________________________________________________

---

##  Submission Requirements

### ✓ Live System URL

**Public URL:** https://................................................  
**Status:** ☐ Verified Working

**Verification Checklist:**
- [ ] URL is accessible
- [ ] Homepage loads  
- [ ] About page works
- [ ] Tasks page loads
- [ ] Status API returns JSON
- [ ] Health check endpoint responds

---

### ✓ Deployment Iteration Log

**File:** [TEAM_DEPLOYMENT_LOG.md](TEAM_DEPLOYMENT_LOG.md)

**Required Evidence:**
- [ ] Team member names and assignments listed
- [ ] Local testing documented
- [ ] Repository cleaning documented  
- [ ] PythonAnywhere setup documented
- [ ] At least 3 completed iterations recorded
- [ ] Issues encountered and solutions documented
- [ ] All team members signed off

**Iteration Completion:**
- [ ] Iteration 1: Initial Deployment ✓
- [ ] Iteration 2: Add New Route ✓  
- [ ] Iteration 3: Template Modification ✓
- [ ] Iteration 4: Debug & Fix Cycle ✓
- [ ] Iteration 5: Feature Enhancement ✓

---

### ✓ Deployment Playbook

**File:** [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md)

**Required Sections:**
- [ ] Quick reference/cheatsheet
- [ ] Pre-deployment checklist
- [ ] Local setup instructions
- [ ] PythonAnywhere deployment steps
- [ ] Post-deployment verification steps
- [ ] Troubleshooting guide
- [ ] Update workflow
- [ ] Team responsibilities documented

**Quality Checks:**
- [ ] Instructions are step-by-step
- [ ] Common errors addressed
- [ ] Solutions provided for errors
- [ ] WSGI configuration clearly explained
- [ ] Version update workflow documented

---

### ✓ Team Deployment Responsibility Record

**Evidence of Team Participation:**

**Each Team Member Must:**
- [ ] Perform at least one deployment step
- [ ] Access and read server logs
- [ ] Understand and explain deployment workflow
- [ ] Document their role in TEAM_DEPLOYMENT_LOG.md

**Team Members & Roles:**

| # | Name | Role | Signature | Date |
|---|------|------|-----------|------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

**All members completed?** ☐ YES / ☐ NO

---

### ✓ Deployment Capability Demonstration

Your team must be able to perform these actions WITHOUT instructions:

**Member 1:** Can __________________________________________  
☐ Run application locally  
☐ Test at least 3 routes  
☐ Show no errors

**Member 2:** Can __________________________________________  
☐ Clean repository (remove unnecessary files)  
☐ Verify requirements.txt is complete  
☐ Commit changes with descriptive message

**Member 3:** Can __________________________________________  
☐ Describe WSGI file purpose  
☐ Identify critical paths in WSGI  
☐ Explain import statement

**Member 4:** Can __________________________________________  
☐ Reload web application on PythonAnywhere  
☐ Access and interpret error logs  
☐ Identify route/status codes in access logs

**Member 5:** Can __________________________________________  
☐ Complete end-to-end deployment cycle  
☐ Test all routes live  
☐ Debug and redeploy independently

---

##  Project Structure

**Verify all files exist:**

```
Project Root/
├── app.py                          ✓ Flask application
├── requirements.txt                ✓ Dependencies
├── .gitignore                      ✓ Git ignore rules
├── README.md                       ✓ Project overview
├── QUICK_START.md                  ✓ 5-minute setup
├── DEPLOYMENT_PLAYBOOK.md          ✓ Main deployment guide
├── DEBUGGING_GUIDE.md              ✓ Troubleshooting
├── TEAM_DEPLOYMENT_LOG.md          ✓ Team progress
│
├── templates/                      ✓ Folder exists
│   ├── base.html                   ✓ Base template
│   ├── index.html                  ✓ Homepage
│   ├── about.html                  ✓ About page
│   ├── tasks.html                  ✓ Task manager
│   ├── 404.html                    ✓ Error page
│   └── 500.html                    ✓ Error page
│
├── venv/                           ✓ Virtual environment
│   ├── Scripts/
│   ├── Lib/
│   └── pyvenv.cfg
│
└── __pycache__/                    (Can be deleted)

Verify: ☐ All files present
```

---

##  Runtime Verification

### Local Testing

```bash
python app.py
# Expected: Flask development server starts
# Expected: "Running on http://127.0.0.1:5000"
```

**Test Results:**
- [ ] App starts without errors
- [ ] Page loads at localhost:5000
- [ ] Homepage displays correctly
- [ ] All routes respond (/, /about, /tasks, /status, /api/health)
- [ ] Error pages work (visit /nonexistent for 404)

### Production Testing

**Live URL:** https://....................................................

**Test Results:**
- [ ] Homepage loads
- [ ] About page works
- [ ] Task page loads
- [ ] API endpoints return JSON
- [ ] Forms submit successfully
- [ ] No console errors (F12)
- [ ] All styling displays
- [ ] Responsive on mobile

---

##  Knowledge Verification Interview

Each team member should be able to answer these questions:

### Core Concepts

1. **What is deployment?**
   - Expected: Ability to explain moving code from local to production

2. **Why is WSGI needed?**
   - Expected: Understand it bridges Flask and web servers

3. **What does the WSGI file do?**
   - Expected: Explain path configuration and Flask app import

### Process Understanding

4. **Walk through the deployment process:**
   - Expected: Describe steps from local testing → repository → upload → WSGI → reload → verify

5. **What would you do if you see "endpoint does not respond"?**
   - Expected: Check WSGI file, verify paths, test locally first

6. **How do you debug a production error?**
   - Expected: Check error logs, reproduce locally, fix, commit, push, pull, reload, verify

### Practical Skills

7. **Show me how you'd add a new route and deploy it:**
   - Expected: Edit app.py, test locally, git operations, pull on server, reload, test live

8. **What would you check if CSS isn't loading?**
   - Expected: Verify app is running, check static file paths, look at browser console

9. **How do you monitor if deployment succeeded?**
   - Expected: Check error logs, test routes, verify no errors

---

##  Documentation Review

### README.md Quality Check
- [ ] Project purpose clearly explained
- [ ] Feature list included
- [ ] Quick start instructions provided  
- [ ] All routes documented
- [ ] Dependencies listed
- [ ] Troubleshooting section included

### DEPLOYMENT_PLAYBOOK.md Quality Check
- [ ] Step-by-step instructions
- [ ] Each major step justified ("why")
- [ ] Expected outputs shown
- [ ] Common errors listed
- [ ] Solutions provided for each error
- [ ] WSGI configuration fully explained
- [ ] Team roles clearly defined

### DEBUGGING_GUIDE.md Quality Check
- [ ] Common errors with causes
- [ ] Diagnostic steps listed
- [ ] Solutions provided
- [ ] Log interpretation explained
- [ ] Testing workflow documented

---

## Lab Learning Outcomes
**Your team demonstrates ability to:**

- [ ] **Deploy** a Flask application to a live server
- [ ] **Test** application functionality in production
- [ ] **Debug** production issues using logs
- [ ] **Iterate** through deployment cycles confidently
- [ ] **Distribute** deployment responsibility across team
- [ ] **Document** deployment process clearly
- [ ] **Troubleshoot** common deployment errors

---

##  Sign-Off

### Team Lead

**Name:** _________________________________  
**Date:** _________________________________  
**Signature:** _________________________________

**Statement:** I certify that our team has completed all deployment objectives and each member can independently deploy, test, and debug the application in production.

---

### Instructor/Supervisor

**Name:** _________________________________  
**Date:** _________________________________  
**Signature:** _________________________________

**Feedback:**

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

---

##  Final Submission

**Submit the following:**

1. ☐ **Team Deployment Log** - Complete TEAM_DEPLOYMENT_LOG.md
2. ☐ **Deployment Playbook** - Complete DEPLOYMENT_PLAYBOOK.md
3. ☐ **Live URL** - Confirmed working link
4. ☐ **Git Repository** - Link to version control with complete code
5. ☐ **This Checklist** - Filled out completely

**Submission Method:**
- Email to: _________________________________
- Or upload to: _________________________________
- Or URL: _________________________________

**Deadline:** _________________________________

---

## 🎓 Post-Lab Reflection

### What Went Well

1. _________________________________________________________________

2. _________________________________________________________________

3. _________________________________________________________________

### What Was Challenging

1. _________________________________________________________________

2. _________________________________________________________________

3. _________________________________________________________________

### What You Learned

1. _________________________________________________________________

2. _________________________________________________________________

3. _________________________________________________________________

### How This Helps Future Development

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

---

##  Final Verification

Before submitting, verify ONE MORE TIME:

- [ ] Live URL works and is accessible
- [ ] GitHub/Git repository has all code
- [ ] TEAM_DEPLOYMENT_LOG.md is complete
- [ ] DEPLOYMENT_PLAYBOOK.md has all sections
- [ ] All team members participated
- [ ] Team knowledge verification completed
- [ ] All documentation reviewed
- [ ] No uncommitted changes in repository

**Ready to submit?** ☐ YES - All items complete

---

**Lab Status:** ☐ In Progress / ☐ Complete / ☐ Submitted

**Last Updated:** _________________________________

**Submission Confirmation:** _________________________________

