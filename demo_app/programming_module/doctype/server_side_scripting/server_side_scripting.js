// Copyright (c) 2026, D_codE and contributors
// For license information, please see license.txt

frappe.ui.form.on("server side scripting", {
    // enable(frm){
    //     frm.call({
    //         doc:frm.doc,
    //         method:"frm_call",
    //         args:{msg:'Hello'},
    //         freeze:true,
    //         freeze_message:__("Calling frm_call method"),
    //         callback(r){
    //             frappe.msgprint(r.message)
    //         }
    //     })
    // }

     enable(frm){
        frappe.call({
            method:"demo_app.programming_module.doctype.client_side_scripting.client_side_scripting.frappe_call",
            args:{msg:'Hello'},
            freeze:true,
            freeze_message:__("Calling frappe_call method"),
            callback(r){
                frappe.msgprint(r.message)
            }
        })
    }


});
 