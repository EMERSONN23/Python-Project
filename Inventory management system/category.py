from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from database import Category, get_session

def add_category(name, description, treeview=None):
    if not name:
        messagebox.showerror('Error', 'Category name is required')
        return
    session = get_session()
    try:
        new_category = Category(name=name, description=description)
        session.add(new_category)
        session.commit()
        messagebox.showinfo('Success', 'Category added successfully')
        if treeview:
            treeview.insert('', 'end', values=(new_category.id, name, description))
    except Exception as e:
        messagebox.showerror('Error', f'Error adding category: {e}')
    finally:
        session.close()

def delete_category(cat_id):
    if not cat_id:
        messagebox.showerror('Error', 'Category ID is required for deletion')
        return
    session = get_session()
    try:
        category = session.query(Category).filter_by(id=cat_id).first()
        if category:
            session.delete(category)
            session.commit()
            messagebox.showinfo('Success', 'Category deleted successfully')
        else:
            messagebox.showerror('Error', 'Category not found')
    except Exception as e:
        messagebox.showerror('Error', f'Error deleting category: {e}')
    finally:
        session.close()

def clear_category_fields(entries):
    for entry in entries:
        if hasattr(entry, 'delete'):
            if hasattr(entry, 'get') and callable(entry.get) and '1.0' in str(entry.get):
                entry.delete(1.0, END)
            else:
                entry.delete(0, END)

def category_form(root):

    global logo

    category_frame=Frame(root,width=1070,height=567,bg='white')
    category_frame.place(x=200,y=100)

    heading_label=Label(category_frame,text='Category Details',font=('times new roman',16,'bold'),bg='#0f4d7d',fg='white')
    heading_label.place(x=0,y=0,relwidth=1)

    back_button=Button(category_frame,text='Back',cursor='hand2',bg='white',command=lambda:category_frame.place_forget())
    back_button.place(x=10,y=40)

    logo=PhotoImage(file='categoryp.png')
    label=Label(category_frame,image=logo,bg='white')
    label.place(x=30,y=100)

    details_frame=Frame(category_frame,bg='white')
    details_frame.place(x=500,y=60,width=600,height=400)

    id_label=Label(details_frame,text='Category ID',font=('times new roman',15,'bold'),bg='white')
    id_label.grid(row=0,column=0,padx=20,sticky='w')
    id_entry=Entry(details_frame,font=('times new roman',15,'bold'),bg='lightyellow')
    id_entry.grid(row=0,column=1,padx=10)

    category_name_label=Label(details_frame,text='Category Name',font=('times new roman',15,'bold'),bg='white')
    category_name_label.grid(row=1,column=0,padx=20,sticky='w')
    category_name_entry=Entry(details_frame,font=('times new roman',15,'bold'),bg='lightyellow')
    category_name_entry.grid(row=1,column=1,padx=20,sticky='w')

    description_label=Label(details_frame,text='Description',font=('times new roman',15,'bold'),bg='white')
    description_label.grid(row=2,column=0,padx=20,sticky='w')
    
    description_text=Text(details_frame,width=20,height=6,font=('times new roman',15,'bold'),bg='lightyellow')
    description_text.grid(row=2,column=1 ,padx=20,pady=20,sticky='w')

    button_Frame=Frame(details_frame, bg='white')
    button_Frame.grid(row=3, column=0, columnspan=2, pady=(2,0), sticky='ew')

    clear_button=Button(button_Frame, text='Clear', width=5, font=('times new roman',15,'bold'), bg='#0f4d7d', fg='white', cursor='hand2', command=lambda:clear_category_fields([id_entry, category_name_entry, description_text]))
    clear_button.pack(side=LEFT, padx=20)

    add_button=Button(button_Frame, text='Add', width=5, font=('times new roman',15,'bold'), bg='#0f4d7d', fg='white', cursor='hand2', command=lambda:add_category(category_name_entry.get(), description_text.get(1.0,END), treeview))
    add_button.pack(side=LEFT, padx=20)

    delete_button=Button(button_Frame, text='Delete', width=5, font=('times new roman',15,'bold'), bg='#0f4d7d', fg='white', cursor='hand2', command=lambda:delete_category(id_entry.get()))
    delete_button.pack(side=LEFT, padx=20)

    treevirew_frame=Frame(category_frame, bg='white')
    treevirew_frame.place(x=530, y=350, width=500, height=200)
     
    scrolly=Scrollbar(treevirew_frame,orient=VERTICAL)
    scrollx=Scrollbar(treevirew_frame,orient=HORIZONTAL)

    treeview=ttk.Treeview(treevirew_frame,columns=('ID','Name','Description'),show='headings',yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
    scrolly.pack(side=RIGHT,fill=Y)
    scrollx.pack(side=BOTTOM,fill=X)
    scrollx.config(command=treeview.xview)
    scrolly.config(command=treeview.yview)
    treeview.pack(fill=BOTH,expand=1)

    treeview.heading('ID',text='Category ID')
    treeview.heading('Name',text='Category Name')
    treeview.heading('Description',text='Description')

    treeview.column('ID',width=80)
    treeview.column('Name',width=140)
    treeview.column('Description',width=300)

    def on_category_select(event):
        selection = treeview.selection()
        if selection:
            item = treeview.item(selection[0])
            values = item['values']
            id_entry.delete(0, END)
            id_entry.insert(0, values[0])
            category_name_entry.delete(0, END)
            category_name_entry.insert(0, values[1])
            description_text.delete(1.0, END)
            description_text.insert(END, values[2])

    treeview.bind('<<TreeviewSelect>>', on_category_select)

    def load_categories():
        session = get_session()
        try:
            treeview.delete(*treeview.get_children())
            categories = session.query(Category).all()
            for category in categories:
                treeview.insert('', 'end', values=(category.id, category.name, category.description))
        finally:
            session.close()

    load_categories()

