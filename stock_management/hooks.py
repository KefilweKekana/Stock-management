from . import __version__ as app_version

app_name = "stock_management"
app_title = "Stock Management"
app_publisher = "Your Company"
app_description = "Modern, easy-to-use stock management with visual controls, barcode support, and low stock alerts"
app_email = "your-email@example.com"
app_license = "MIT"

# Desk Pages - Main dashboard
desk_pages = ["stock-dashboard"]

# Document events
doc_events = {
    "Stock Entry": {
        "on_submit": "stock_management.api.on_stock_entry_submit",
    },
    "Item": {
        "validate": "stock_management.api.check_reorder_level",
    }
}

# Scheduled tasks for alerts
scheduler_events = {
    "daily": [
        "stock_management.alerts.send_low_stock_alerts"
    ],
    "hourly": [
        "stock_management.alerts.check_critical_stock"
    ]
}

# Custom fields to be added
after_install = "stock_management.install.after_install"

# Override standard methods
# override_whitelisted_methods = {
#     "erpnext.stock.get_item_details.get_item_details": "stock_management.api.get_item_details"
# }
