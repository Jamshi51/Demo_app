# Copyright (c) 2026, D_codE and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
	columns, data = [], []
	columns=get_columns()
	cs_data=get_cs_data(filters)

	if not cs_data:
		frappe.msgprint("No records found")
		return columns,cs_data
	
	data=[]
	for d in cs_data:
		row=frappe._dict({
			"first_name":d.first_name,
			"dob":d.dob,
			"age":d.age
		})
		data.append(row)

	chart=get_chart_data(data)
	summery=get_summery(data)
    
	return columns, data,None,chart,summery
def get_columns():
	return [
		{
           "fieldname":"first_name",
			"label":("Name"),
			"fieldtype":"Data",
			"width":"120"
		},
		{
			"fieldname":"dob",
			"label":("DOB"),
			"fieldtype":"Date",
			"width":"120"
		},
		{
			"fieldname":"age",
			"label":("Age"),
			"fieldtype":"Int",
			"width":"120"
		},
	]

def get_cs_data(filters):
	conditions=get_conditions(filters)
	data=frappe.get_all(
		doctype="server side scripting",
		fields=["first_name","dob","age"],
		filters=conditions,
		order_by="first_name desc"
	)
	return data






def get_conditions(filters):
	conditions={}
	for key,value in filters.items():
		if filters.get(key):
			conditions[key]=value
	return conditions


def get_chart_data(data):
	if not data:
		return None
	labels=['age<=45','age>45']
	age_data={
		      'age<=45':0,
		      'age>45':0
		   }
	datasets=[]
	for entry in data:
		if entry.age<=45:
			age_data['age<=45']+=1
		else:
			age_data['age>45']+=1

	datasets.append({
		'name':'age chart',
		'values':[age_data.get('age<=45'),age_data.get('age>45')]
	})


	chart={
		'data':{
			'labels':labels,
			'datasets':datasets
		},
		'type':'bar',
		'height':300,
	}
	return chart


def get_summery(data):
	if not data:
		return None
	age_below_45,age_above_45=0,0
	for entry in data:
		if entry.age<=45:
			age_below_45+=1
		else:
			age_above_45+=1
	return[
		{
			'value':age_below_45,
			'indicator':'green',
			'label':'Age below 45',
			'datatype':'Int',
		},
		{
			'value':age_above_45,
			'indicator':'red',
			'label':'Age above 45',
			'datatype':'Int',
		}
	]

