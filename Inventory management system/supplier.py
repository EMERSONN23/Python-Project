from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from database import Supplier, get_session

def add_supplier(invoice, name, contact, description, treeview=None):
    if not all([invoice, name, contact]):
        messagebox.showerror('Error', 'Invoice, Name and Contact are required')
        return
    session = get_session()
    try:
        new_supplier = Supplier(invoice_no=invoice, name=name, contact=contact, description=description)
        session.add(new_supplier)
        session.commit()
        messagebox.showinfo('Success', 'Supplier added successfully')
        if treeview:
            treeview.insert('', 'end', values=(invoice, name, contact, description))
    except Exception as e:
        messagebox.showerror('Error', f'Error adding supplier: {e}')
    finally:
        session.close()

def update_supplier(invoice, name, contact, description):
    if not invoice:
        messagebox.showerror('Error', 'Invoice No is required for update')
        return
    session = get_session()
    try:
        supplier = session.query(Supplier).filter_by(invoice_no=invoice).first()
        if supplier:
            supplier.name = name
            supplier.contact = contact
            supplier.description = description
            session.commit()
            messagebox.showinfo('Success', 'Supplier updated successfully')
        else:
            messagebox.showerror('Error', 'Supplier not found')
    except Exception as e:
        messagebox.showerror('Error', f'Error updating supplier: {e}')
    finally:
        session.close()

def delete_supplier(invoice):
    if not invoice:
        messagebox.showerror('Error', 'Invoice No is required for deletion')
        return
    session = get_session()
    try:
        supplier = session.query(Supplier).filter_by(invoice_no=invoice).first()
        if supplier:
            session.delete(supplier)
            session.commit()
            messagebox.showinfo('Success', 'Supplier deleted successfully')
        else:
            messagebox.showerror('Error', 'Supplier not found')
    except Exception as e:
        messagebox.showerror('Error', f'Error deleting supplier: {e}')
    finally:
        session.close()

def clear_supplier_fields(entries):
    for entry in entries:
        if hasattr(entry, 'delete'):
            if hasattr(entry, 'get') and callable(entry.get) and '1.0' in str(entry.get):
                entry.delete(1.0, END)
            else:
                entry.delete(0, END)

def supplier_form(root):
    supplier_frame=Frame(root,width=1070,height=567,bg='white')
    supplier_frame.place(x=200,y=100)

    heading_label=Label(supplier_frame,text='Supplier Details',font=('times new roman',16,'bold'),bg='#0f4d7d',fg='white')
    heading_label.place(x=0,y=0,relwidth=1)

    back_button=Button(supplier_frame,text='Back',cursor='hand2',bg='white',command=lambda:supplier_frame.place_forget())
    back_button.place(x=10,y=40)


    left_frame=Frame(supplier_frame,bg='white')
    left_frame.place(x=10,y=100)

    invoice_label=Label(left_frame,text='Invoice No',font=('times new roman',15,'bold'),bg='white')
    invoice_label.grid(row=0,column=0,padx=10,pady=10,sticky='w')
    invoice_entry=Entry(left_frame,font=('times new roman',15,'bold'),bg='lightyellow')
    invoice_entry.grid(row=0,column=1,padx=10,pady=10,sticky='w')

    name_label=Label(left_frame,text='Supplier Name',font=('times new roman',15,'bold'),bg='white')
    name_label.grid(row=1,column=0,padx=10,pady=10,sticky='w')
    name_entry=Entry(left_frame,font=('times new roman',15,'bold'),bg='lightyellow')
    name_entry.grid(row=1,column=1,padx=10,pady=10,sticky='w')

    contact_label=Label(left_frame,text='Contact No',font=('times new roman',15,'bold'),bg='white')
    contact_label.grid(row=2,column=0,padx=10,pady=10,sticky='w')
    contact_entry=Entry(left_frame,font=('times new roman',15,'bold'),bg='lightyellow')
    contact_entry.grid(row=2,column=1,padx=10,pady=10,sticky='w')

    description_label=Label(left_frame,text='Description',font=('times new roman',15,'bold'),bg='white')
    description_label.grid(row=3,column=0,padx=10,pady=25,sticky='w')
    description_text=Text(left_frame,width=20,height=6,font=('times new roman',15,'bold'),bg='lightyellow')
    description_text.grid(row=3,column=1,padx=10,pady=25,sticky='w')

    button_Frame=Frame(left_frame,bg='white')
    button_Frame.grid(row=4,column=0,columnspan=2,pady=10)

    add_button=Button(button_Frame,text='Add',width=5,font=('times new roman',15,'bold'),bg='#0f4d7d',fg='white',cursor='hand2',command=lambda:add_supplier(invoice_entry.get(), name_entry.get(), contact_entry.get(), description_text.get(1.0,END), treeview))
    add_button.grid(row=0,column=0,padx=10)

    update_button=Button(button_Frame,text='Update',width=5,font=('times new roman',15,'bold'),bg='#0f4d7d',fg='white',cursor='hand2',command=lambda:update_supplier(invoice_entry.get(), name_entry.get(), contact_entry.get(), description_text.get(1.0,END))) 
    update_button.grid(row=0,column=1,padx=10)

    delete_button=Button(button_Frame,text='Delete',width=5,font=('times new roman',15,'bold'),bg='#0f4d7d',fg='white',cursor='hand2',command=lambda:delete_supplier(invoice_entry.get()))
    delete_button.grid(row=0,column=2,padx=10)

    clear_button=Button(button_Frame,text='Clear',width=5,font=('times new roman',15,'bold'),bg='#0f4d7d',fg='white',cursor='hand2',command=lambda:clear_supplier_fields([invoice_entry, name_entry, contact_entry, description_text]))
    clear_button.grid(row=0,column=3,padx=10) 

    right_frame=Frame(supplier_frame,bg='white')
    right_frame.place(x=565,y=95,width=500,height=350)

    search_frame=Frame(right_frame,bg='white')
    search_frame.pack(pady=(0,20))

    num_label=Label(search_frame,text='Invoice No',font=('times new roman',15,'bold'),bg='white')
    num_label.grid(row=0,column=0,padx=10,pady=10,sticky='w')
    search_entry=Entry(search_frame,font=('times new roman',15,'bold'),bg='lightyellow',width=10)
    search_entry.grid(row=0,column=1,padx=10,pady=10,sticky='w')

    def search_supplier():
        search_value = search_entry.get()
        if not search_value:
            messagebox.showerror('Error', 'Please enter invoice number to search')
            return
        session = get_session()
        try:
            supplier = session.query(Supplier).filter_by(invoice_no=search_value).first()
            treeview.delete(*treeview.get_children())
            if supplier:
                treeview.insert('', 'end', values=(supplier.invoice_no, supplier.name, supplier.contact, supplier.description))
                invoice_entry.delete(0, END)
                invoice_entry.insert(0, supplier.invoice_no)
                name_entry.delete(0, END)
                name_entry.insert(0, supplier.name)
                contact_entry.delete(0, END)
                contact_entry.insert(0, supplier.contact)
                description_text.delete(1.0, END)
                description_text.insert(END, supplier.description)
            else:
                messagebox.showinfo('Info', 'No supplier found with this invoice number')
        finally:
            session.close()

    def show_all_suppliers():
        session = get_session()
        try:
            treeview.delete(*treeview.get_children())
            suppliers = session.query(Supplier).all()
            for supplier in suppliers:
                treeview.insert('', 'end', values=(supplier.invoice_no, supplier.name, supplier.contact, supplier.description))
        finally:
            session.close()

    search_button=Button(search_frame,text='Search',font=('times new roman',15,'bold'),bg='#0f4d7d',fg='white',cursor='hand2',command=search_supplier)
    search_button.grid(row=0,column=2,padx=10)

    show_button=Button(search_frame,text='Show All',font=('times new roman',15,'bold'),bg='#0f4d7d',fg='white',cursor='hand2',command=show_all_suppliers)
    show_button.grid(row=0,column=3,padx=10)
    
    show_all_suppliers()
 
    scrolly=Scrollbar(right_frame,orient=VERTICAL)
    scrollx=Scrollbar(right_frame,orient=HORIZONTAL)

    treeview=ttk.Treeview(right_frame,columns=('Invoice','Name','Contact','Description'),show='headings',yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
    scrolly.pack(side=RIGHT,fill=Y)
    scrollx.pack(side=BOTTOM,fill=X)
    scrollx.config(command=treeview.xview)
    scrolly.config(command=treeview.yview)
    treeview.pack(fill=BOTH,expand=1)
    treeview.heading('Invoice',text='Invoice ID')
    treeview.heading('Name',text='Supplier Name')
    treeview.heading('Contact',text='Supplier Contact')
    treeview.heading('Description',text='Description')

    treeview.column('Invoice',width=80)
    treeview.column('Name',width=160)
    treeview.column('Contact',width=120)
    treeview.column('Description',width=300)
    


