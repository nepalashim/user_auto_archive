{
    "name": "User Auto-Archive",
    "version": "1.0",
    "summary": "Automatically archive inactive users and track activity",
    "description": """
        Tracks user login activity.
        Automatically archives inactive users.
        Admins can unarchive manually.
        All actions are logged for audit purposes.
    """,
    "author": "Ashim",
    "category": "Tools",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/res_users_view.xml",
        "views/auto_archive_log_views.xml",
        "data/cron.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
