# Copyright (c) 2026, D_codE and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Clientsidescripting(Document):
    pass
	
@frappe.whitelist()
def frappe_call(msg):
      import time
      time.sleep(5)
    #   self.mobile_no=9048255171
      frappe.msgprint(msg)
    # return "Hi this message from frm_call"
