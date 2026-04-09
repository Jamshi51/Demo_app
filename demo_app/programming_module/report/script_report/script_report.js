// Copyright (c) 2026, D_codE and contributors
// For license information, please see license.txt

frappe.query_reports["Script report"] = {
	"filters": [
		{
			"fieldname":"name",
			"label":__("server side scripting"),
			"fieldtype":"Link",
			"options":"server side scripting"
		},
		{
			"fieldname":"dob",
			"label":__("DOB"),
			"fieldtype":"Date"
		},
		{
			"fieldname":"age",
			"label":__("Age"),
			"fieldtype":"Int"
		}

	]
};
