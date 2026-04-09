# Copyright (c) 2026, D_codE and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class serversidescripting(Document):

	# def validate(self):
	#   frappe.msgprint("Hello...")

	# def before_save(self):
	# 	frappe.throw("Eroor arrised")
    

	# def before_insert(self):
	# 	frappe.throw("inert...")
    
	# def after_insert(self):
	# 	frappe.throw("inerting...")
    
    # def on_update(self):
	#      frappe.msgprint("updated succefullly...")
    

	# def before_submit(self):
	#      frappe.msgprint("before submit")
    
	# def on_submit(self):
	#      frappe.msgprint("after submit")
    
    # def on_cancel(self):
	#      frappe.msgprint("cancel")
    
	# def on_trash(self):
	#      frappe.msgprint("trash")
    
	# def after_delete(self):
	#      frappe.msgprint("deleted")
    
    #    fetch values in server side scripting
	# def validate(self):
	# 	frappe.msgprint(("Full name is '{0}'").format(self.first_name+" "+self.middle_name+" "+self.last_name))


	#   OR
	# def validate(self):
	# 	full_name=self.first_name+" "+self.middle_name+" "+self.last_name
	# 	frappe.msgprint(f"Full name is '{full_name}'")
    

	# fetch values in child table
    # def validate(self):
    #     for row in self.get("family_members"):
    #         frappe.msgprint(("'{0}',Name is '{1}',The relation is '{2}'").format(row.idx,row.name1,row.relation))
    


	#    fetching document (frappe.get_doc(doctype,name))
	# def validate(self):
	# 	self.get_document()

	# def get_document(self):
	# 	doc = frappe.get_doc("Client side scripting", self.client_side_doc)
	# 	frappe.msgprint(
	# 		("The name is '{0}' and age is '{1}'").format(
	# 			doc.first_name, doc.age
	# 		)
	# 	)
	

	#   fetching child table value

    # def validate(self):
    #       self.get_document()

    # def get_document(self):
    #   doc = frappe.get_doc("Client side scripting", self.client_side_doc)

    #   for row in doc.get("family_members"):
    #     frappe.msgprint(
    #         ("{0}, Family member name is '{1}' and the relation is '{2}'").format(
    #             row.idx, row.name1, row.relation
    #         )
    #     )
    

	#    create new document 
    # def validate(self):
    #     self.new_document()
    # def new_document(self):
    #     doc=frappe.new_doc("Client side scripting")
    #     doc.first_name="Asna"
    #     doc.middle_name="P"
    #     doc.last_name="Rasheed"
    #     doc.append("family_members",{"name1":"Raseena","relation":"Sister","age":27})
    #     doc.insert()
    


	# delete document
    # def validate(self):
    #     frappe.delete_doc("Client side scripting","PR-0020")
    

	# Document methods
    # 1.doc.insert()
    # def validate(self):
    #     self.new_document()
    # def new_document(self):
    #     doc=frappe.new_doc("Client side scripting")
    #     doc.first_name="Asna"
    #     doc.middle_name="P"
    #     doc.last_name="Rasheed"
    #     doc.insert()
    
	# some escape hatches
    # doc.insert(
    #     ignore_permissions=True
    #     ignore_links=True
    #     ignore_if_duplicate=True
    #     ignore_mandatory=True
	# )


	# 2.doc.save
    # def validate(self):
    #     self.new_document()
    # def new_document(self):
    #     doc=frappe.new_doc("Client side scripting")
    #     doc.first_name="Jamsheela"
    #     doc.age=22
    #     doc.save()
    #     doc.save(
    #         ignore_permissions=True
    #         ignore_version=True
	# 	)
    

	#3. delete document
    # def validate(self):
    #     frappe.delete_doc("Client side scripting","PR-0020")
    

	# # 4.doc.db_set
    # def validate(self):
    #     self.db_set_document()
    # def db_set_document(self):
    #     doc=frappe.get_doc("Client side scripting","PR-0020")
    #     doc.db_set('age',25)
    

    # feching all document
    # def validate(self):
    #     self.get_list()
    # def get_list(self):
    #     doc=frappe.get_list("Client side scripting",
    #                         filters={'enable':1},
    #                         fields=['first_name','age'])
    #     for d in doc:
    #         frappe.msgprint(("Name is '{0}' and he/she is '{1}' years old").format(d.first_name,d.age))
    

	#   or
    # def validate(self):
    #     self.get_all()
    # def get_all(self):
    #     doc=frappe.get_all("Client side scripting")
    #     for d in doc:
    #         frappe.msgprint(("The name is '{0}' and he/she is '{1}' yeaars old").format(d.first_name,d.age))
        

    # get_value method
    # def validate(self):
    #     self.get_value()
    # def get_value(self):
    #     first_name,age=frappe.db.get_value("Client side scripting",'PR-0020',['first_name','age'])
    #     frappe.msgprint(("Name is '{0}' and he/she is '{1}' years old").format(first_name,age))
    

	# # set_value method
    # def validate(self):
    #     self.set_value()
    # def set_value(self):
    #     frappe.db.set_value("Client side scripting",'PR-0020','age',20)
    

	#  check whether the document is existing or not
    # def validate(self):
           
    #     if frappe.db.exists("Client side scripting",'PR-0050'):
    #         frappe.msgprint(("This document is existing"))
    #     else:
    #          frappe.msgprint(("Not exist "))
    


	# count()
    # def validate(self):
    #     count=frappe.db.count("Client side scripting",{'enable':1})
    #     frappe.msgprint(("The enable document count is {0}").format(count))
    

	# write sql query in frappe
    # def validate(self):
    #     self.sql()
    # def sql(self):
    #     data=frappe.db.sql("""SELECT
    #                              first_name,
    #                              age
    #                           FROM
    #                              `tabClient side scripting`
    #                           WHERE
    #                               enable=1
    #                        """,as_dict=1)
        
    #     for d in data:
    #         frappe.msgprint(("The first name is '{0}' and last name is '{1}'").format(d.first_name,d.last_name))
        

   @frappe.whitelist()
   def frm_call(self,msg):
      import time
      time.sleep(5)
      self.mobile_no=9048255171
    #   frappe.msgprint(msg)
    #   return "Hi this message from frm_call"