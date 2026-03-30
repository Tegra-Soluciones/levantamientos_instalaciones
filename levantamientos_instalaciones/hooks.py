app_name = "levantamientos_instalaciones"
app_title = "Levantamientos Instalaciones"
app_publisher = "Equipo TI"
app_description = "App para levantamientos y reportes"
app_email = "soporte@example.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "levantamientos_instalaciones",
# 		"logo": "/assets/levantamientos_instalaciones/logo.png",
# 		"title": "Levantamientos Instalaciones",
# 		"route": "/levantamientos_instalaciones",
# 		"has_permission": "levantamientos_instalaciones.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/levantamientos_instalaciones/css/levantamientos_instalaciones.css"
# app_include_js = "/assets/levantamientos_instalaciones/js/levantamientos_instalaciones.js"

# include js, css files in header of web template
# web_include_css = "/assets/levantamientos_instalaciones/css/levantamientos_instalaciones.css"
# web_include_js = "/assets/levantamientos_instalaciones/js/levantamientos_instalaciones.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "levantamientos_instalaciones/public/scss/website"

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
# app_include_icons = "levantamientos_instalaciones/public/icons.svg"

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

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "levantamientos_instalaciones.utils.jinja_methods",
# 	"filters": "levantamientos_instalaciones.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "levantamientos_instalaciones.install.before_install"
# after_install = "levantamientos_instalaciones.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "levantamientos_instalaciones.uninstall.before_uninstall"
# after_uninstall = "levantamientos_instalaciones.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "levantamientos_instalaciones.utils.before_app_install"
# after_app_install = "levantamientos_instalaciones.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "levantamientos_instalaciones.utils.before_app_uninstall"
# after_app_uninstall = "levantamientos_instalaciones.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "levantamientos_instalaciones.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"levantamientos_instalaciones.tasks.all"
# 	],
# 	"daily": [
# 		"levantamientos_instalaciones.tasks.daily"
# 	],
# 	"hourly": [
# 		"levantamientos_instalaciones.tasks.hourly"
# 	],
# 	"weekly": [
# 		"levantamientos_instalaciones.tasks.weekly"
# 	],
# 	"monthly": [
# 		"levantamientos_instalaciones.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "levantamientos_instalaciones.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "levantamientos_instalaciones.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "levantamientos_instalaciones.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["levantamientos_instalaciones.utils.before_request"]
# after_request = ["levantamientos_instalaciones.utils.after_request"]

# Job Events
# ----------
# before_job = ["levantamientos_instalaciones.utils.before_job"]
# after_job = ["levantamientos_instalaciones.utils.after_job"]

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
# 	"levantamientos_instalaciones.auth.validate"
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

