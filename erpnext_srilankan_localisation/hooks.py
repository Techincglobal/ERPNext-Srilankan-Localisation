app_name = "erpnext_srilankan_localisation"
app_title = "Erpnext Srilankan Localisation"
app_publisher = "Techincglobal"
app_description = "Sri Lankan Localisation for ERPNext"
app_email = "servers@techincglobal.com"
app_license = "mit"
app_logo_url = "/assets/erpnext_srilankan_localisation/images/erpnext-srilankan-localisation-logo.svg"

# Apps
# ------------------

required_apps = ["erpnext"]

fixtures = [
	{"dt": "Print Format", "filters": [["name", "=", "Tax Invoice - LK"]]},
]

jinja = {
	"methods": [
		"erpnext_srilankan_localisation.utils.jinja.get_address_display",
		"erpnext_srilankan_localisation.utils.jinja.get_contact_number_from_contact",
	]
}


# Each item in the list will be shown as an app in the apps page
add_to_apps_screen = [
	{
		"name": app_name,
		"logo": app_logo_url,
		"title": app_title,
		"route": "/desk/sri-lanka-localisation",
	}
]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `erpnext_srilankan_localisation/dock/erpnext_srilankan_localisation/erpnext_srilankan_localisation.json`
# for git to carry.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/erpnext_srilankan_localisation/css/erpnext_srilankan_localisation.css"
app_include_js = "/assets/erpnext_srilankan_localisation/js/naming_series_help.js"

# include js, css files in header of web template
# web_include_css = "/assets/erpnext_srilankan_localisation/css/erpnext_srilankan_localisation.css"
# web_include_js = "/assets/erpnext_srilankan_localisation/js/erpnext_srilankan_localisation.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "erpnext_srilankan_localisation/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# soft icon used by the dock and sidebar header
app_include_icons = ["/assets/erpnext_srilankan_localisation/icons/module-icons.svg"]

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "erpnext_srilankan_localisation.utils.jinja_methods",
# 	"filters": "erpnext_srilankan_localisation.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "erpnext_srilankan_localisation.install.before_install"
after_install = "erpnext_srilankan_localisation.install.after_install"
setup_wizard_complete = "erpnext_srilankan_localisation.install.after_setup_wizard"

# Uninstallation
# ------------

# before_uninstall = "erpnext_srilankan_localisation.uninstall.before_uninstall"

# after_uninstall = "erpnext_srilankan_localisation.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "erpnext_srilankan_localisation.utils.before_app_install"
# after_app_install = "erpnext_srilankan_localisation.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "erpnext_srilankan_localisation.utils.before_app_uninstall"
# after_app_uninstall = "erpnext_srilankan_localisation.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "erpnext_srilankan_localisation.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "erpnext_srilankan_localisation.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Company": {
		"on_update": "erpnext_srilankan_localisation.overrides.company.on_update",
	},
	"Sales Invoice": {
		"autoname": "erpnext_srilankan_localisation.utils.naming.autoname_with_annual_sequence",
		"validate": "erpnext_srilankan_localisation.utils.naming.validate_posting_date_locked",
		"on_trash": "erpnext_srilankan_localisation.utils.naming.revert_annual_sequence_on_delete",
		"before_submit": "erpnext_srilankan_localisation.overrides.validations.validate_sales_invoice",
	},
	"Purchase Invoice": {
		"autoname": "erpnext_srilankan_localisation.utils.naming.autoname_with_annual_sequence",
		"validate": "erpnext_srilankan_localisation.utils.naming.validate_posting_date_locked",
		"on_trash": "erpnext_srilankan_localisation.utils.naming.revert_annual_sequence_on_delete",
	},
}

naming_series_variables = {
	"TYY": "erpnext_srilankan_localisation.utils.naming.parse_naming_series_variable",
	"MMM": "erpnext_srilankan_localisation.utils.naming.parse_naming_series_variable",
	"TYYYY": "erpnext_srilankan_localisation.utils.naming.parse_naming_series_variable",
}


# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"erpnext_srilankan_localisation.tasks.all"
# 	],
# 	"daily": [
# 		"erpnext_srilankan_localisation.tasks.daily"
# 	],
# 	"hourly": [
# 		"erpnext_srilankan_localisation.tasks.hourly"
# 	],
# 	"weekly": [
# 		"erpnext_srilankan_localisation.tasks.weekly"
# 	],
# 	"monthly": [
# 		"erpnext_srilankan_localisation.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "erpnext_srilankan_localisation.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "erpnext_srilankan_localisation.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "erpnext_srilankan_localisation.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "erpnext_srilankan_localisation.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["erpnext_srilankan_localisation.utils.before_request"]
# after_request = ["erpnext_srilankan_localisation.utils.after_request"]

# Job Events
# ----------
# before_job = ["erpnext_srilankan_localisation.utils.before_job"]
# after_job = ["erpnext_srilankan_localisation.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"erpnext_srilankan_localisation.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []
