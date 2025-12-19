{
    "name": "Digizilla",
    "version": "17.0.1.0.0",
    "summary": "Simple Digizilla record manager",
    "description": "Module providing Digizilla model with kanban, form and list views.",
    "category": "Custom",
    "author": "Auto-generated",
    "license": "LGPL-3",
    "depends": ["base", "contacts", "mail"],
    "data": [
        "security/ir.model.access.csv",
        "views/digizilla_views.xml",
        "report/digizilla_report.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "addons/digizilla/static/src/js/hide_create.js",
        ],
    },
    "installable": True,
    "application": True,
    "auto_install": False,
}
