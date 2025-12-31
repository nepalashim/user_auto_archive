# User Auto Archive

## Module Name
**user_auto_archive**

## Version
Compatible with Odoo 17

## Category
Administration / Users

## Summary
This module automatically archives inactive users using an Odoo Scheduled Action (cron job).  
It helps administrators keep the system clean by disabling users who have been inactive for a defined period.

---

## Key Features

- Automatically archives inactive users
- Uses Odoo Scheduled Actions (ir.cron)
- Can be executed manually for testing
- Configurable execution interval
- Safe default cron priority
- Logs execution for traceability (if logging is enabled)

---

## Important Notes

- This module works only inside **Odoo backend**
- It does **NOT** apply to:
  - Odoo website public pages
  - `/web` frontend routes
  - External websites (e.g., Instagram, opened in another tab)
- The **Website App must be installed** if you expect any website-related behavior (this module itself does not affect websites)

---

## Dependencies

Required core modules:
- `base`

Recommended:
- `web` (for technical/debug access)

---

## Installation

1. Copy the module into your custom addons directory:  custom_addons/user_auto_archive

2.  Update the apps list:
- Enable **Developer Mode**
- Go to **Apps**
- Click **Update Apps List**

3. Install the module:
- Search for **User Auto Archive**
- Click **Install**

---

## Module Structure:
user_auto_archive/
.
├── data
│   └── cron.xml
├── __init__.py
├── __manifest__.py
├── models
│   ├── auto_archive_log.py
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── auto_archive_log.cpython-310.pyc
│   │   ├── __init__.cpython-310.pyc
│   │   ├── res_users.cpython-310.pyc
│   │   └── user_activity.cpython-310.pyc
│   ├── res_users.py
│   └── user_activity.py
├── __pycache__
│   └── __init__.cpython-310.pyc
├── README.md
├── security
│   ├── ir.model.access.csv
│   └── security.xml
├── Testing-Verification-surface-level
│   ├── excludefromautoarchive.png
│   ├── Screenshot from 2025-12-31 16-32-01.png
│   ├── Screenshot from 2025-12-31 16-33-02.png
│   ├── Screenshot from 2025-12-31 16-36-57.png
│   ├── Screenshot from 2025-12-31 16-39-15.png
│   ├── Screenshot from 2025-12-31 16-41-00.png
│   └── Screenshot from 2025-12-31 16-45-36.png
└── views
    ├── auto_archive_log_views.xml
    ├── menu.xml
    └── res_users_view.xml


## Debug Mode & Module Verification Guide

### Step 1: Turn on Debug Mode

Open your Odoo 17 instance in the browser.

Add ?debug=1 at the end of your URL:

http://localhost:8017/web?debug=1

Or use ?debug=assets if you want full debug including JS assets.

Once debug is on, you’ll notice extra menus appear under Settings.

---

### Step 2: Check Module Installation

Go to Apps → Installed Apps.

Find your module, e.g., User Auto Archive.

Click the module to see details:

Dependencies

Technical objects (Models, Fields, Views, Scheduled Actions)

---

### Step 3: Inspect Models and Fields

Navigate to: Settings → Technical → Database Structure → Models

Search for your module’s models, e.g., res.users (for extension) or user.auto.archive.log.

Click the model to see:

Fields: Check for your custom fields (exclude_from_auto_archive, last_login_custom, etc.)

Field Types: Date, Boolean, Many2one, etc.

Required / Readonly / Default values

You can also check inherited models. If your model extends res.users, it should appear there with added fields.

---

### Step 4: Verify Views

Go to Settings → Technical → User Interface → Views

Search by your module or by model name:

e.g., res.users.form.auto.unarchive

Open the view to check:

Inherited views

Custom buttons, fields, and xpath modifications

Correct placement of your fields and buttons

You can preview the view by clicking on “View Form” or “View Tree” depending on the view type.

---

### Step 5: Check Scheduled Actions (Cron Jobs)

Go to Settings → Technical → Automation → Scheduled Actions

Search for your cron, e.g., “Auto Archive Users”

Verify:

Model: Should point to your user archive model or method

Function: The function your cron calls

Interval: e.g., Daily

Active checkbox: Must be ticked for cron to run

You can run it manually by selecting the cron and clicking Run Manually to test behavior.

---

### Step 6: Verify Logs / Audit Trail Model

Navigate to the audit model:

Settings → Technical → Database Structure → Models → user.auto.archive.log

Check fields:

User archived

Archive timestamp

Exclusion reason (if implemented)

You can also go to:

Settings → Technical → User Interface → Views

and check the tree and form views for logs.

---

## Testing Checklist

- Cron exists and is active
- Cron runs manually without errors
- Inactive users are archived
- Active or excluded users remain unchanged
- Logs are created correctly (if enabled)


