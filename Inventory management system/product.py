from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from database import Product, Category, Supplier, get_session

def add_product(name, category_id, supplier_invoice, price, quantity, description, treeview=None):
    if not all([name, category_id, supplier_invoice, price]):
        messagebox.showerror('Error', 'Name, Category, Supplier and Price are required')
        return
    session = get_session()
    try:
        new_product = Product(name=name, category_id=int(category_id), supplier_invoice=supplier_invoice, 
                            price=float(price), quantity=int(quantity or 0), description=description)
        session.add(new_product)
        session.commit()
        messagebox.showinfo('Success', 'Product added successfully')
        if treeview:
            category = session.query(Category).filter_by(id=category_id).first()
            supplier = session.query(Supplier).filter_by(invoice_no=supplier_invoice).first()
            treeview.insert('', 'end', values=(new_product.id, name, category.name if category else '', 
                                             supplier.name if supplier else '', price, quantity, description))
    except Exception as e:
        messagebox.showerror('Error', f'Error adding product: {e}')
    finally:
        session.close()

def update_product(product_id, name, category_id, supplier_invoice, price, quantity, description):
    if not product_id:
        messagebox.showerror('Error', 'Product ID is required for update')
        return
    session = get_session()
    try:
        product = session.query(Product).filter_by(id=product_id).first()
        if product:
            product.name = name
            product.category_id = int(category_id) if category_id else product.category_id
            product.supplier_invoice = supplier_invoice
            product.price = float(price) if price else product.price
            product.quantity = int(quantity) if quantity else product.quantity
            product.description = description
            session.commit()
            messagebox.showinfo('Success', 'Product updated successfully')
        else:
            messagebox.showerror('Error', 'Product not found')
    except Exception as e:
        messagebox.showerror('Error', f'Error updating product: {e}')
    finally:
        session.close()

def delete_product(product_id):
    if not product_id:
        messagebox.showerror('Error', 'Product ID is required for deletion')
        return
    session = get_session()
    try:
        product = session.query(Product).filter_by(id=product_id).first()
        if product:
            session.delete(product)
            session.commit()
            messagebox.showinfo('Success', 'Product deleted successfully')
        else:
            messagebox.showerror('Error', 'Product not found')
    except Exception as e:
        messagebox.showerror('Error', f'Error deleting product: {e}')
    finally:
        session.close()

def clear_product_fields(entries):
    for entry in entries:
        if hasattr(entry, 'delete'):
            if hasattr(entry, 'get') and callable(entry.get) and '1.0' in str(entry.get):
                entry.delete(1.0, END)
            else:
                entry.delete(0, END)
        elif hasattr(entry, 'set'):
            entry.set('')

def product_form(root):
    product_frame = Frame(root, width=1070, height=567, bg='white')
    product_frame.place(x=200, y=100)
    
    heading_label = Label(product_frame, text='Product Management', font=('times new roman', 16, 'bold'), bg='#0f4d7d', fg='white')
    heading_label.place(x=0, y=0, relwidth=1)
    
    back_button = Button(product_frame, text='Back', cursor='hand2', bg='white', command=lambda: product_frame.place_forget())
    back_button.place(x=10, y=40)
    
    # Top frame for treeview
    top_frame = Frame(product_frame, bg='white')
    top_frame.place(x=0, y=70, relwidth=1, height=250)
    
    # Search frame
    search_frame = Frame(top_frame, bg='white')
    search_frame.pack(pady=10)
    
    search_combobox = ttk.Combobox(search_frame, values=('ID', 'Name', 'Category'), font=('times new roman', 12), state='readonly')
    search_combobox.set('Search By')
    search_combobox.grid(row=0, column=0, padx=20)
    
    search_entry = Entry(search_frame, font=('times new roman', 12), bg='lightyellow')
    search_entry.grid(row=0, column=1)
    
    search_button = Button(search_frame, text='Search', font=('times new roman', 12), width=10, cursor='hand2', fg='white', bg='#0f4d7d')
    search_button.grid(row=0, column=2, padx=20)
    
    show_all_button = Button(search_frame, text='Show All', font=('times new roman', 12), width=10, cursor='hand2', fg='white', bg='#0f4d7d')
    show_all_button.grid(row=0, column=3)
    
    # Treeview
    scrolly = Scrollbar(top_frame, orient=VERTICAL)
    scrollx = Scrollbar(top_frame, orient=HORIZONTAL)
    
    product_treeview = ttk.Treeview(top_frame, columns=('ID', 'Name', 'Category', 'Supplier', 'Price', 'Quantity', 'Description'), 
                                   show='headings', yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
    scrolly.pack(side=RIGHT, fill=Y)
    scrollx.pack(side=BOTTOM, fill=X)
    scrollx.config(command=product_treeview.xview)
    scrolly.config(command=product_treeview.yview)
    product_treeview.pack(pady=(10, 0))
    
    # Treeview headings
    product_treeview.heading('ID', text='Product ID')
    product_treeview.heading('Name', text='Product Name')
    product_treeview.heading('Category', text='Category')
    product_treeview.heading('Supplier', text='Supplier')
    product_treeview.heading('Price', text='Price')
    product_treeview.heading('Quantity', text='Quantity')
    product_treeview.heading('Description', text='Description')
    
    # Column widths
    product_treeview.column('ID', width=80)
    product_treeview.column('Name', width=150)
    product_treeview.column('Category', width=120)
    product_treeview.column('Supplier', width=120)
    product_treeview.column('Price', width=100)
    product_treeview.column('Quantity', width=100)
    product_treeview.column('Description', width=200)
    
    # Detail frame
    detail_frame = Frame(product_frame, bg='white')
    detail_frame.place(x=30, y=330)
    
    # Product ID
    id_label = Label(detail_frame, text='Product ID', font=('times new roman', 12), bg='white')
    id_label.grid(row=0, column=0, padx=20, pady=10, sticky='w')
    id_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    id_entry.grid(row=0, column=1, padx=20, pady=10)
    
    # Product Name
    name_label = Label(detail_frame, text='Product Name', font=('times new roman', 12), bg='white')
    name_label.grid(row=0, column=2, padx=20, pady=10, sticky='w')
    name_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    name_entry.grid(row=0, column=3, padx=20, pady=10)
    
    # Category
    category_label = Label(detail_frame, text='Category', font=('times new roman', 12), bg='white')
    category_label.grid(row=0, column=4, padx=20, pady=10, sticky='w')
    category_combobox = ttk.Combobox(detail_frame, font=('times new roman', 12), width=18, state='readonly')
    category_combobox.grid(row=0, column=5, padx=20, pady=10)
    
    # Supplier
    supplier_label = Label(detail_frame, text='Supplier', font=('times new roman', 12), bg='white')
    supplier_label.grid(row=1, column=0, padx=20, pady=10, sticky='w')
    supplier_combobox = ttk.Combobox(detail_frame, font=('times new roman', 12), width=18, state='readonly')
    supplier_combobox.grid(row=1, column=1, padx=20, pady=10)
    
    # Price
    price_label = Label(detail_frame, text='Price', font=('times new roman', 12), bg='white')
    price_label.grid(row=1, column=2, padx=20, pady=10, sticky='w')
    price_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    price_entry.grid(row=1, column=3, padx=20, pady=10)
    
    # Quantity
    quantity_label = Label(detail_frame, text='Quantity', font=('times new roman', 12), bg='white')
    quantity_label.grid(row=1, column=4, padx=20, pady=10, sticky='w')
    quantity_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    quantity_entry.grid(row=1, column=5, padx=20, pady=10)
    
    # Description
    description_label = Label(detail_frame, text='Description', font=('times new roman', 12), bg='white')
    description_label.grid(row=2, column=0, padx=20, pady=10, sticky='w')
    description_text = Text(detail_frame, width=20, height=3, font=('times new roman', 12), bg='lightyellow')
    description_text.grid(row=2, column=1, padx=20, pady=10, sticky='w')
    
    # Button frame
    button_frame = Frame(product_frame, bg='white')
    button_frame.place(x=180, y=480)
    
    add_button = Button(button_frame, text='Add', font=('times new roman', 12), width=10, cursor='hand2', fg='white', bg='#0f4d7d')
    add_button.grid(row=0, column=0, padx=20)
    
    update_button = Button(button_frame, text='Update', font=('times new roman', 12), width=10, cursor='hand2', fg='white', bg='#0f4d7d')
    update_button.grid(row=0, column=1, padx=20)
    
    delete_button = Button(button_frame, text='Delete', font=('times new roman', 12), width=10, cursor='hand2', fg='white', bg='#0f4d7d')
    delete_button.grid(row=0, column=2, padx=20)
    
    clear_button = Button(button_frame, text='Clear', font=('times new roman', 12), width=10, cursor='hand2', fg='white', bg='#0f4d7d')
    clear_button.grid(row=0, column=3, padx=20)
    
    # Load categories and suppliers
    def load_dropdowns():
        session = get_session()
        try:
            categories = session.query(Category).all()
            suppliers = session.query(Supplier).all()
            
            category_values = [f"{cat.id}:{cat.name}" for cat in categories]
            supplier_values = [f"{sup.invoice_no}:{sup.name}" for sup in suppliers]
            
            category_combobox['values'] = category_values
            supplier_combobox['values'] = supplier_values
        finally:
            session.close()
    
    def load_products():
        session = get_session()
        try:
            product_treeview.delete(*product_treeview.get_children())
            products = session.query(Product).all()
            for product in products:
                category_name = product.category.name if product.category else 'N/A'
                supplier_name = product.supplier.name if product.supplier else 'N/A'
                product_treeview.insert('', 'end', values=(product.id, product.name, category_name, 
                                                         supplier_name, product.price, product.quantity, product.description))
        finally:
            session.close()
    
    def search_product():
        search_by = search_combobox.get()
        search_value = search_entry.get()
        if search_by == 'Search By' or not search_value:
            messagebox.showerror('Error', 'Please select search type and enter value')
            return
        
        session = get_session()
        try:
            product_treeview.delete(*product_treeview.get_children())
            if search_by == 'ID':
                products = session.query(Product).filter(Product.id == int(search_value)).all()
            elif search_by == 'Name':
                products = session.query(Product).filter(Product.name.like(f'%{search_value}%')).all()
            elif search_by == 'Category':
                products = session.query(Product).join(Category).filter(Category.name.like(f'%{search_value}%')).all()
            
            for product in products:
                category_name = product.category.name if product.category else 'N/A'
                supplier_name = product.supplier.name if product.supplier else 'N/A'
                product_treeview.insert('', 'end', values=(product.id, product.name, category_name, 
                                                         supplier_name, product.price, product.quantity, product.description))
        except ValueError:
            messagebox.showerror('Error', 'Invalid ID format')
        finally:
            session.close()
    
    def on_product_select(event):
        selection = product_treeview.selection()
        if selection:
            item = product_treeview.item(selection[0])
            values = item['values']
            id_entry.delete(0, END)
            id_entry.insert(0, values[0])
            name_entry.delete(0, END)
            name_entry.insert(0, values[1])
            price_entry.delete(0, END)
            price_entry.insert(0, values[4])
            quantity_entry.delete(0, END)
            quantity_entry.insert(0, values[5])
            description_text.delete(1.0, END)
            description_text.insert(END, values[6])
    
    # Bind events
    product_treeview.bind('<<TreeviewSelect>>', on_product_select)
    search_button.config(command=search_product)
    show_all_button.config(command=load_products)
    
    # Configure buttons
    add_button.config(command=lambda: add_product(name_entry.get(), 
                                                 category_combobox.get().split(':')[0] if ':' in category_combobox.get() else '',
                                                 supplier_combobox.get().split(':')[0] if ':' in supplier_combobox.get() else '',
                                                 price_entry.get(), quantity_entry.get(), 
                                                 description_text.get(1.0, END), product_treeview))
    
    update_button.config(command=lambda: update_product(id_entry.get(), name_entry.get(),
                                                       category_combobox.get().split(':')[0] if ':' in category_combobox.get() else '',
                                                       supplier_combobox.get().split(':')[0] if ':' in supplier_combobox.get() else '',
                                                       price_entry.get(), quantity_entry.get(),
                                                       description_text.get(1.0, END)))
    
    delete_button.config(command=lambda: delete_product(id_entry.get()))
    clear_button.config(command=lambda: clear_product_fields([id_entry, name_entry, category_combobox, 
                                                            supplier_combobox, price_entry, quantity_entry, description_text]))
    
    # Load initial data
    load_dropdowns()
    load_products()