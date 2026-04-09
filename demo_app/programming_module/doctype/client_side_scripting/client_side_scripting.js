// Copyright (c) 2026, D_codE and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Client side scripting", {

    // Fetching values
    // after_save(frm){
    //     // frappe.msgprint(__("The full name is '{0}'",
    //     //     [frm.doc.first_name + " "+ frm.doc.middle_name+" "+frm.doc.last_name]
    //     // ))


    //     let full_name=[
    //         frm.doc.first_name,
    //         frm.doc.middle_name,
    //         frm.doc.last_name
    //     ].join(" ")
    //     frappe.msgprint(__("The full name is {0}",[full_name]))


    //     for(let row of frm.doc.family_members){
    //         frappe.msgprint(__("{0},The family member name is {1},and relation is {2}",[row.idx,row.name1,row.relation]))
    //     }
    // }



   

       


 	// refresh(frm) {
        // frappe.msgprint("Hello")
        // frappe.throw("This is an error");
        
	// },
    // onload(frm){
    //     frappe.msgprint("Hello decode from onload event")
    // }
    // validate(frm){
    //     frappe.msgprint("Hello from 'validate' event")
    // }
    // before_save(frm){
    //     frappe.throw("Hello from 'before save' evnet")
    // }
    // after_save(frm){
    //     frappe.msgprint("successful..")
    // }
    // enable(frm){
    //     frappe.msgprint("enabled...")
    // }
    // age(frm){
    //     frappe.throw("Only eligible for age upto 18")
    // }
    // family_members_on_form_rendered(frm){
    //     frappe.msgprint("Family members editing..")
    // }
    // before_submit(frm){
    //     frappe.throw("cant submit..")
    // }
    // on_submit(frm){
    //     frappe.msgprint("cant submit..")
    // }
    // before_cancel(frm){
    //     frappe.throw("Cant cancel...")
    // }
    // after_cancel(frm){
    //     frappe.throw("cancelled...")
    // }
//  }
// );


// frappe.ui.form.on("Family members",{
//     // name1(frm){
//     //     frappe.msgprint("Hello...")
//     // }
//     age(frm,cdt,cdn){
//         frappe.msgprint("HIII..")
//     }
// })



    // set intro in document
// frappe.ui.form.on("Client side scripting",{
//     refresh(frm){
//         // frm.set_intro("Now you create a new client side scripting")      set intro at the top of the form

        // if(frm.is_new()){                                                     /*if the form is new,it become run,otherwise cant run*/
//             frm.set_intro("You can create new client scripting doctype")
//         }
    
//     }
// })



    // set value to the fields and add value to child field
// frappe.ui.form.on("Client side scripting",{
//     validate(frm){
//         // frm.set_value('full_name',frm.doc.first_name+" "+frm.doc.middle_name+" "+frm.doc.last_name)  /*set a value to a field*/
        
//         let row=frm.add_child("family_members",{
//             name1:"Bushra",
//             relation:"Mother",
//             age:45,
//         })
//     }
// })



   // set up doctype field property
// frappe.ui.form.on("Client side scripting",{
//     enable(frm){
//         // frm.set_df_property('first_name','reqd',1)     /* when enable apply first name will be mandatory*/
//         // frm.set_df_property('middle_name','read_only',1)    /*when enable apply middle name will be read only*/
//         frm.toggle_reqd('age',true)    /* Mandatory */
//     }   
// }) 




    //  add button in document
frappe.ui.form.on("Client side scripting",{
    refresh(frm){
        // frm.add_custom_button("Click here",()=>{      /*add a button in docuent*/
        //     frappe.msgprint("You clicked this button")
        // })


        frm.add_custom_button("Click 1",()=>{
            frappe.msgprint(__("you clicked 1"));
        },'click me')

        frm.add_custom_button("Click 2",()=>{
            frappe.msgprint(__("you clicked 2"));
        },'click me')
    }
})


