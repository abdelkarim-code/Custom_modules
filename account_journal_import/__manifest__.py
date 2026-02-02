# -*- coding: utf-8 -*-
{
    "name": "Journal Entry Import (CSV/XLSX) - Misc Operations",
    "version": "19.0.1.0.0",
    "category": "Accounting",
    "summary": "Import journal items into Miscellaneous Operations with validation preview",
    "depends": ["account"],
    "data": [
        "security/ir.model.access.csv",
        "views/account_move_view.xml",
        "views/misc_import_wizard_view.xml",
    ],
    "installable": True,
    "application": False,
    "license": "LGPL-3",
}
