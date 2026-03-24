{
    "name": "Catering Management",
    "depends": ["base","point_of_sale", "mail", "product", "account", "stock", "portal"],
    "application": True,
    "data": [
        "security/group.xml",
        "security/ir.model.access.csv",
        "security/record_rules.xml",
        "data/sequence_data.xml",
        "views/catering_orders_view.xml",
        "views/catering_menuitem_view.xml",
        "views/catering_menu.xml",
        "views/quotation_template.xml",
        "views/email_template.xml",
        "views/email_reminder.xml",
        "views/activity_reminder.xml",
        "views/portal_home.xml",
        "views/portal_template.xml",
        "report/report.xml",
        "report/report_template.xml",
        "report/wizard_template.xml",
        "report/custom_report.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "catering/static/src/js/pos_order.js",
            "catering/static/src/xml/pos_screen.xml",

        ],
        "web.assets_backend": [
            "catering/static/src/js/action_manger.js",
        ],
        "web.assets_frontend": [
            "catering/static/src/image/bill.svg",
        ],
    },
}
