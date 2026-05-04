from tkinter import *
from tkinter import ttk
from tkcalendar import DateEntry
import pymysql
from employees import employee_form
from supplier import supplier_form
from category import category_form
from product import product_form
from sales import sales_form
from database import get_counts
import datetime

def main_dashboard():
    #GUI
    root=Tk()
    root.title('Dashboard')
    root.geometry('1270x668+0+0')
    root.resizable(0,0)
    root.config(bg='white')

    bg_image=PhotoImage(file='Inventorym.png')
    titlelabel=Label(root, image=bg_image,compound=LEFT,text=' Inventory Management System  ', font=('times new roman', 30, 'bold'), bg='#010c48', fg='white',anchor='w',padx=20)
    titlelabel.place(x=0, y=0,relwidth=1)

    def logout():
        root.destroy()
        import login
        login.login_window()

    logoutButton=Button(root,text='Logout',font=('times new roman',20,'bold'),fg='#010c48', command=logout)
    logoutButton.place(x=1100,y=10)


    # Function to update date and time
    def update_datetime():
        now = datetime.datetime.now()
        date_str = now.strftime('%m/%d/%Y')
        time_str = now.strftime('%I:%M:%S %p')
        subtitleLabel.config(text=f'Welcome  Admin\t\t Date:{date_str}\t\tTime:{time_str}')
        root.after(1000, update_datetime)

    subtitleLabel=Label(root,font=('times new roman',15),bg="#327c9e")
    subtitleLabel.place(x=0,y=70,relwidth=1)
    update_datetime()

    leftframe=Frame(root)
    leftframe.place(x=0,y=102,width=200,height=555)

    logoImage=PhotoImage(file='checklistmm.png')
    imageLabel=Label(leftframe,image=logoImage)
    imageLabel.pack()

    menuLabel=Label(leftframe,text='Menu',font=('times new roman',20,'bold'),bg='#009688',fg='white')
    menuLabel.pack(fill=X)

    employee_icon=PhotoImage(file='mann.png')
    employee_button=Button(leftframe, image=employee_icon,compound=LEFT,text=' Employee',font=('times new roman',20,'bold'),command=lambda:employee_form(root))
    employee_button.pack(fill=X)

    supplier_icon=PhotoImage(file='supplier.png')
    supplier_button=Button(leftframe, image=supplier_icon,compound=LEFT ,text='  Supplier ',font=('times new roman',20,'bold'),command=lambda:supplier_form(root))
    supplier_button.pack(fill=X)

    category_icon=PhotoImage(file='category.png')
    category_button=Button(leftframe, image=category_icon,compound=LEFT ,text='  Category ',font=('times new roman',20,'bold'),command=lambda:category_form(root))
    category_button.pack(fill=X)

    product_icon=PhotoImage(file='productss.png')
    product_button=Button(leftframe, image=product_icon,compound=LEFT ,text='  Product  ',font=('times new roman',20,'bold'),command=lambda:product_form(root))
    product_button.pack(fill=X)

    sale_icon=PhotoImage(file='saless.png')
    sale_button=Button(leftframe, image=sale_icon,compound=LEFT ,text='  Sales     ',font=('times new roman',20,'bold'),command=lambda:sales_form(root))
    sale_button.pack(fill=X)

    exit_icon=PhotoImage(file='exit.png')
    exit_button=Button(leftframe, image=exit_icon,compound=LEFT ,text='  Exit       ',font=('times new roman',20,'bold'), command=root.destroy)
    exit_button.pack(fill=X)

    employee_frame=Frame(root,bg='#327c9e',bd=3,relief=RIDGE)
    employee_frame.place(x=400,y=110,height=170,width=280)
    total_employee_icon=PhotoImage(file='totalstaff.png')
    total_employee_icon_label=Label(employee_frame,image=total_employee_icon,bg='#327c9e')
    total_employee_icon_label.pack(pady=10)

    total_employee_label=Label(employee_frame,text='Total Employees',bg='#327c9e',font=('times new roman',20,'bold'),fg='white')
    total_employee_label.pack()


    total_employee_count_label=Label(employee_frame,text='0',bg='#327c9e',font=('times new roman',40,'bold'),fg='white')
    total_employee_count_label.pack()


    category_frame=Frame(root,bg="#d50b0b",bd=3,relief=RIDGE)
    category_frame.place(x=400,y=290,height=170,width=280)
    total_category_icon=PhotoImage(file='totalcategory.png')
    total_category_icon_label=Label(category_frame,image=total_category_icon,bg='#d50b0b')
    total_category_icon_label.pack(pady=10)

    total_category_label=Label(category_frame,text='Total Categories',bg='#d50b0b',font=('times new roman',20,'bold'),fg='white')
    total_category_label.pack()


    total_category_count_label=Label(category_frame,text='0',bg='#d50b0b',font=('times new roman',40,'bold'),fg='white')
    total_category_count_label.pack()


    supplier_frame=Frame(root,bg='#2b0be0',bd=3,relief=RIDGE)
    supplier_frame.place(x=800,y=110,height=170,width=280)
    total_supplier_icon=PhotoImage(file='totalsupply.png')
    total_supplier_icon_label=Label(supplier_frame,image=total_supplier_icon,bg='#2b0be0')
    total_supplier_icon_label.pack(pady=10)

    total_supplier_label=Label(supplier_frame,text='Total Suppliers',bg='#2b0be0',font=('times new roman',20,'bold'),fg='white')
    total_supplier_label.pack()


    total_supplier_count_label=Label(supplier_frame,text='0',bg='#2b0be0',font=('times new roman',40,'bold'),fg='white')
    total_supplier_count_label.pack()

    product_frame=Frame(root,bg="#0bd5b3",bd=3,relief=RIDGE)
    product_frame.place(x=800,y=290,height=170,width=280)
    total_product_icon=PhotoImage(file='totalproducts.png')
    total_product_icon_label=Label(product_frame,image=total_product_icon,bg='#0bd5b3')
    total_product_icon_label.pack(pady=10)

    total_product_label=Label(product_frame,text='Total Products',bg='#0bd5b3',font=('times new roman',20,'bold'),fg='white')
    total_product_label.pack()


    total_product_count_label=Label(product_frame,text='0',bg='#0bd5b3',font=('times new roman',40,'bold'),fg='white')
    total_product_count_label.pack()


    sale_frame=Frame(root,bg="#070707",bd=3,relief=RIDGE)
    sale_frame.place(x=600,y=470,height=170,width=280)
    total_sale_icon=PhotoImage(file='total sales.png')
    total_sale_icon_label=Label(sale_frame,image=total_sale_icon,bg='#070707')
    total_sale_icon_label.pack(pady=10)

    total_sale_label=Label(sale_frame,text='Total Sales',bg='#070707',font=('times new roman',20,'bold'),fg='white')
    total_sale_label.pack()


    total_sale_count_label=Label(sale_frame,text='0',bg='#070707',font=('times new roman',40,'bold'),fg='white')
    total_sale_count_label.pack()

    def update_counts():
        try:
            employee_count, supplier_count, category_count, product_count, sale_count = get_counts()
            total_employee_count_label.config(text=str(employee_count))
            total_supplier_count_label.config(text=str(supplier_count))
            total_category_count_label.config(text=str(category_count))
            total_product_count_label.config(text=str(product_count))
            total_sale_count_label.config(text=str(sale_count))
        except Exception as e:
            print(f"Error updating counts: {e}")
        root.after(5000, update_counts)  # Update every 5 seconds

    update_counts()  # Initial count update



    root.mainloop()



if __name__ == '__main__':
    import login
    login.login_window()

