from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import DateEntry
from database import Sale, Product, get_session
import datetime

def add_sale(product_id, quantity, treeview=None):
    if not all([product_id, quantity]):
        messagebox.showerror('Error', 'Product and Quantity are required')
        return
    
    session = get_session()
    try:
        product = session.query(Product).filter_by(id=int(product_id)).first()
        if not product:
            messagebox.showerror('Error', 'Product not found')
            return
        
        sale_qty = int(quantity)
        if product.quantity < sale_qty:
            messagebox.showerror('Error', f'Insufficient stock. Available: {product.quantity}')
            return
        
        total_price = product.price * sale_qty
        sale_date = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        new_sale = Sale(product_id=int(product_id), quantity=sale_qty, total_price=total_price, sale_date=sale_date)
        session.add(new_sale)
        
        # Update product quantity
        product.quantity -= sale_qty
        
        session.commit()
        messagebox.showinfo('Success', f'Sale recorded successfully. Total: ${total_price:.2f}')
        
        if treeview:
            treeview.insert('', 'end', values=(new_sale.id, product.name, sale_qty, f'${product.price:.2f}', f'${total_price:.2f}', sale_date))
    except Exception as e:
        messagebox.showerror('Error', f'Error recording sale: {e}')
    finally:
        session.close()

def clear_sale_fields(entries):
    for entry in entries:
        if hasattr(entry, 'delete'):
            entry.delete(0, END)
        elif hasattr(entry, 'set'):
            entry.set('')

def sales_form(root):
    sales_frame = Frame(root, width=1070, height=567, bg='white')
    sales_frame.place(x=200, y=100)
    
    heading_label = Label(sales_frame, text='Sales Management', font=('times new roman', 16, 'bold'), bg='#0f4d7d', fg='white')
    heading_label.place(x=0, y=0, relwidth=1)
    
    back_button = Button(sales_frame, text='Back', cursor='hand2', bg='white', command=lambda: sales_frame.place_forget())
    back_button.place(x=10, y=40)
    
    # Left frame for sale entry
    left_frame = Frame(sales_frame, bg='white')
    left_frame.place(x=30, y=80)
    
    # Product selection
    product_label = Label(left_frame, text='Select Product', font=('times new roman', 15, 'bold'), bg='white')
    product_label.grid(row=0, column=0, padx=10, pady=10, sticky='w')
    product_combobox = ttk.Combobox(left_frame, font=('times new roman', 15), width=25, state='readonly')
    product_combobox.grid(row=0, column=1, padx=10, pady=10)
    
    # Quantity
    quantity_label = Label(left_frame, text='Quantity', font=('times new roman', 15, 'bold'), bg='white')
    quantity_label.grid(row=1, column=0, padx=10, pady=10, sticky='w')
    quantity_entry = Entry(left_frame, font=('times new roman', 15), bg='lightyellow')
    quantity_entry.grid(row=1, column=1, padx=10, pady=10)
    
    # Available stock display
    stock_label = Label(left_frame, text='Available Stock', font=('times new roman', 15, 'bold'), bg='white')
    stock_label.grid(row=2, column=0, padx=10, pady=10, sticky='w')
    stock_display = Label(left_frame, text='0', font=('times new roman', 15), bg='lightgray', relief=SUNKEN)
    stock_display.grid(row=2, column=1, padx=10, pady=10, sticky='w')
    
    # Price display
    price_label = Label(left_frame, text='Unit Price', font=('times new roman', 15, 'bold'), bg='white')
    price_label.grid(row=3, column=0, padx=10, pady=10, sticky='w')
    price_display = Label(left_frame, text='$0.00', font=('times new roman', 15), bg='lightgray', relief=SUNKEN)
    price_display.grid(row=3, column=1, padx=10, pady=10, sticky='w')
    
    # Total display
    total_label = Label(left_frame, text='Total Amount', font=('times new roman', 15, 'bold'), bg='white')
    total_label.grid(row=4, column=0, padx=10, pady=10, sticky='w')
    total_display = Label(left_frame, text='$0.00', font=('times new roman', 15, 'bold'), bg='lightgreen', relief=SUNKEN)
    total_display.grid(row=4, column=1, padx=10, pady=10, sticky='w')
    
    # Buttons
    button_frame = Frame(left_frame, bg='white')
    button_frame.grid(row=5, column=0, columnspan=2, pady=20)
    
    record_sale_button = Button(button_frame, text='Record Sale', font=('times new roman', 15, 'bold'), 
                               bg='#0f4d7d', fg='white', cursor='hand2', width=12)
    record_sale_button.grid(row=0, column=0, padx=10)
    
    clear_button = Button(button_frame, text='Clear', font=('times new roman', 15, 'bold'), 
                         bg='#0f4d7d', fg='white', cursor='hand2', width=12)
    clear_button.grid(row=0, column=1, padx=10)
    
    # Right frame for sales history
    right_frame = Frame(sales_frame, bg='white')
    right_frame.place(x=500, y=80, width=550, height=450)
    
    history_label = Label(right_frame, text='Sales History', font=('times new roman', 16, 'bold'), bg='white')
    history_label.pack(pady=10)
    
    # Search frame
    search_frame = Frame(right_frame, bg='white')
    search_frame.pack(pady=10)
    
    date_label = Label(search_frame, text='Filter by Date:', font=('times new roman', 12), bg='white')
    date_label.grid(row=0, column=0, padx=5)
    
    date_entry = DateEntry(search_frame, font=('times new roman', 12), width=12, state='readonly', date_pattern='yyyy-mm-dd')
    date_entry.grid(row=0, column=1, padx=5)
    
    filter_button = Button(search_frame, text='Filter', font=('times new roman', 12), bg='#0f4d7d', fg='white', cursor='hand2')
    filter_button.grid(row=0, column=2, padx=5)
    
    show_all_sales_button = Button(search_frame, text='Show All', font=('times new roman', 12), bg='#0f4d7d', fg='white', cursor='hand2')
    show_all_sales_button.grid(row=0, column=3, padx=5)
    
    # Sales treeview
    scrolly = Scrollbar(right_frame, orient=VERTICAL)
    scrollx = Scrollbar(right_frame, orient=HORIZONTAL)
    
    sales_treeview = ttk.Treeview(right_frame, columns=('ID', 'Product', 'Quantity', 'Unit Price', 'Total', 'Date'), 
                                 show='headings', yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
    scrolly.pack(side=RIGHT, fill=Y)
    scrollx.pack(side=BOTTOM, fill=X)
    scrollx.config(command=sales_treeview.xview)
    scrolly.config(command=sales_treeview.yview)
    sales_treeview.pack(fill=BOTH, expand=1)
    
    # Treeview headings
    sales_treeview.heading('ID', text='Sale ID')
    sales_treeview.heading('Product', text='Product')
    sales_treeview.heading('Quantity', text='Qty')
    sales_treeview.heading('Unit Price', text='Unit Price')
    sales_treeview.heading('Total', text='Total')
    sales_treeview.heading('Date', text='Date')
    
    # Column widths
    sales_treeview.column('ID', width=60)
    sales_treeview.column('Product', width=120)
    sales_treeview.column('Quantity', width=60)
    sales_treeview.column('Unit Price', width=80)
    sales_treeview.column('Total', width=80)
    sales_treeview.column('Date', width=120)
    
    # Functions
    def load_products():
        session = get_session()
        try:
            products = session.query(Product).filter(Product.quantity > 0).all()
            product_values = [f"{prod.id}:{prod.name} (Stock: {prod.quantity})" for prod in products]
            product_combobox['values'] = product_values
        finally:
            session.close()
    
    def update_product_info(event=None):
        selected = product_combobox.get()
        if ':' in selected:
            product_id = selected.split(':')[0]
            session = get_session()
            try:
                product = session.query(Product).filter_by(id=int(product_id)).first()
                if product:
                    stock_display.config(text=str(product.quantity))
                    price_display.config(text=f'${product.price:.2f}')
                    update_total()
            finally:
                session.close()
    
    def update_total(event=None):
        try:
            selected = product_combobox.get()
            quantity = quantity_entry.get()
            if ':' in selected and quantity:
                product_id = selected.split(':')[0]
                session = get_session()
                try:
                    product = session.query(Product).filter_by(id=int(product_id)).first()
                    if product:
                        total = product.price * int(quantity)
                        total_display.config(text=f'${total:.2f}')
                finally:
                    session.close()
        except:
            total_display.config(text='$0.00')
    
    def load_sales():
        session = get_session()
        try:
            sales_treeview.delete(*sales_treeview.get_children())
            sales = session.query(Sale).all()
            for sale in sales:
                product_name = sale.product.name if sale.product else 'N/A'
                unit_price = sale.product.price if sale.product else 0
                sales_treeview.insert('', 'end', values=(sale.id, product_name, sale.quantity, 
                                                       f'${unit_price:.2f}', f'${sale.total_price:.2f}', sale.sale_date))
        finally:
            session.close()
    
    def filter_sales_by_date():
        selected_date = date_entry.get_date().strftime('%Y-%m-%d')
        session = get_session()
        try:
            sales_treeview.delete(*sales_treeview.get_children())
            sales = session.query(Sale).filter(Sale.sale_date.like(f'{selected_date}%')).all()
            for sale in sales:
                product_name = sale.product.name if sale.product else 'N/A'
                unit_price = sale.product.price if sale.product else 0
                sales_treeview.insert('', 'end', values=(sale.id, product_name, sale.quantity, 
                                                       f'${unit_price:.2f}', f'${sale.total_price:.2f}', sale.sale_date))
        finally:
            session.close()
    
    def record_sale():
        selected = product_combobox.get()
        if ':' in selected:
            product_id = selected.split(':')[0]
            add_sale(product_id, quantity_entry.get(), sales_treeview)
            load_products()  # Refresh product list to update stock info
            update_product_info()  # Update displayed stock
    
    def clear_fields():
        clear_sale_fields([product_combobox, quantity_entry])
        stock_display.config(text='0')
        price_display.config(text='$0.00')
        total_display.config(text='$0.00')
    
    # Bind events
    product_combobox.bind('<<ComboboxSelected>>', update_product_info)
    quantity_entry.bind('<KeyRelease>', update_total)
    
    # Configure buttons
    record_sale_button.config(command=record_sale)
    clear_button.config(command=clear_fields)
    filter_button.config(command=filter_sales_by_date)
    show_all_sales_button.config(command=load_sales)
    
    # Load initial data
    load_products()
    load_sales()