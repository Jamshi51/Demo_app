frappe.pages['new-page'].on_page_load = function(wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Test page',
		single_column: true
	});
	page.set_title("My page")
	page.set_indicator('Saved','green')
	page.set_primary_action('+ New page doctype',()=>frappe.msgprint("clicked new"))
	page.set_secondary_action('Refresh',()=>frappe.msgprint('Refreshed'))
	page.add_menu_item('Send email',()=>frappe.msgprint('Email send'))
	page.add_action_item('Delete',()=>frappe.msgprint('Deleted'))

	let field=page.add_field({
		label:'status',
		fieldtype:'Select',
		fieldname:'status',
		options:[
			'open',
			'closed',
			'cancelled'
		],
		change(){
           frappe.msgprint(field.get_value());
		}
	})
	// $(frappe.render_template("new_page",{})).appendTo(page.body)
	$(frappe.render_template("new_page",{data:"hELLLOOOOO"})).appendTo(page.body)
}
