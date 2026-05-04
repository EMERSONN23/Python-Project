from tkinter import *
from tkinter import ttk
from tkcalendar import DateEntry
from sqlalchemy import create_engine, Column, Integer, String, Date
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import Text as SQLText
from tkinter import messagebox

Base = declarative_base()

class Employee(Base):
    __tablename__ = 'employee'
    empID = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))
    email = Column(String(100))
    gender = Column(String(10))
    dob = Column(String(20))
    contact = Column(String(30))
    employment_type = Column(String(50))
    education = Column(String(50))
    work_shift = Column(String(50))
    address = Column(SQLText)
    doj = Column(String(30))
    salary = Column(String(50))
    usertype = Column(String(50))
    password = Column(String(50))

engine = create_engine('sqlite:///inventory_management.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

def add_employee(empID, name, email, gender, dob, contact, employment_type, education, work_shift, address, doj, salary, user_type, password, treeview=None):
    if (
        empID == '' or name == '' or email == '' or gender == 'Select Gender' or contact == '' or employment_type == '' or education == 'Select Education Level'
        or work_shift == 'Select Shift' or address == '\n' or salary == '' or user_type == 'Select User Type' or password == ''):
        messagebox.showerror('Error', 'All fields are required')
        return
    try:
        new_employee = Employee(empID=empID, name=name, email=email, gender=gender, dob=dob, contact=contact,
                                employment_type=employment_type, education=education, work_shift=work_shift,
                                address=address, doj=doj, salary=salary, usertype=user_type, password=password)
        session.add(new_employee)
        session.commit()
        messagebox.showinfo('Success', 'Employee added successfully')
        # Show new employee in treeview if provided
        if treeview is not None:
            treeview.insert('', 'end', values=(new_employee.empID, new_employee.name, new_employee.email, new_employee.gender, new_employee.dob, new_employee.contact, new_employee.employment_type, new_employee.education, new_employee.work_shift, new_employee.address, new_employee.doj, new_employee.salary, new_employee.usertype))
    except Exception as e:
        messagebox.showerror('Error', f'Error adding employee: {e}')


def update_employee(empID, name, email, gender, dob, contact, employment_type, education, work_shift, address, doj, salary, user_type, password):
    if empID == '':
        messagebox.showerror('Error', 'EmpID is required for update')
        return
    try:
        employee = session.query(Employee).filter_by(empID=empID).first()
        if employee:
            employee.name = name
            employee.email = email
            employee.gender = gender
            employee.dob = dob
            employee.contact = contact
            employee.employment_type = employment_type
            employee.education = education
            employee.work_shift = work_shift
            employee.address = address
            employee.doj = doj
            employee.salary = salary
            employee.usertype = user_type
            employee.password = password
            session.commit()
            messagebox.showinfo('Success', 'Employee updated successfully')
        else:
            messagebox.showerror('Error', 'Employee not found')
    except Exception as e:
        messagebox.showerror('Error', f'Error updating employee: {e}')


def delete_employee(empID):
    if empID == '':
        messagebox.showerror('Error', 'EmpID is required for deletion')
        return
    try:
        employee = session.query(Employee).filter_by(empID=empID).first()
        if employee:
            session.delete(employee)
            session.commit()
            messagebox.showinfo('Success', 'Employee deleted successfully')
        else:
            messagebox.showerror('Error', 'Employee not found')
    except Exception as e:
        messagebox.showerror('Error', f'Error deleting employee: {e}')


def clear_fields(entries):
    for entry in entries:
        if hasattr(entry, 'delete'):
            entry.delete(0, END)
        elif hasattr(entry, 'set'):
            entry.set('')
        elif hasattr(entry, 'get') and callable(entry.get):
            entry.delete(1.0, END)

def employee_form(root):
    employee_frame=Frame(root,width=1070,height=567,bg='white')
    employee_frame.place(x=200,y=100)
    heading_Label=Label(employee_frame,text='Manage Employee Details',font=('times new roman',16,'bold'),bg='#0f4d7d',fg='white')
    heading_Label.place(x=0,y=0,relwidth=1)

  

    top_frame=Frame(employee_frame,bg='white')
    top_frame.place(x=0,y=40,relwidth=1,height=235)
    back_button=Button(employee_frame,text='Back',cursor='hand2',bg='white',command=lambda:employee_frame.place_forget())
    back_button.place(x=10,y=40)
    search_frame=Frame(top_frame,bg='white')
    search_frame.pack()
    search_combobox=ttk.Combobox(search_frame,values=('ID','Name','Email'),font=('times new roman',12),state='readonly')
    search_combobox.set('Search By')
    search_combobox.grid(row=0,column=0,padx=20)
    search_entry=Entry(search_frame,font=('times new roman',12),bg='lightyellow')
    search_entry.grid(row=0,column=1)
    search_button=Button(search_frame,text='Search',font=('times new roman',12),width=10,cursor='hand2',fg='white',bg='#0f4d7d')
    search_button.grid(row=0,column=2,padx=20)
    show_all_button = Button(search_frame, text='Show All', font=('times new roman',12), width=10, cursor='hand2', fg='white', bg='#0f4d7d')
    show_all_button.grid(row=0, column=3)

    horizontal_scrollbar=Scrollbar(top_frame,orient=HORIZONTAL)
    vertical_scrollbar=Scrollbar(top_frame,orient=VERTICAL)

    empployee_treeview=ttk.Treeview(top_frame,columns=('empID','name','email','gender','dob','contact','employment_type','education','work_shift','address','doj','salary','usertype'),show='headings',yscrollcommand=vertical_scrollbar.set,xscrollcommand=horizontal_scrollbar.set)
    horizontal_scrollbar.pack(side=BOTTOM,fill=X)
    vertical_scrollbar.pack(side=RIGHT,fill=Y,pady=(10,0))
    horizontal_scrollbar.config(command=empployee_treeview.xview)
    vertical_scrollbar.config(command=empployee_treeview.yview)
    empployee_treeview.pack(pady=(10,0))

    empployee_treeview.heading('empID',text='EmpID')
    empployee_treeview.heading('name',text='Name')
    empployee_treeview.heading('email',text='Email')
    empployee_treeview.heading('gender',text='Gender')
    empployee_treeview.heading('dob',text='Date of Birth')
    empployee_treeview.heading('contact',text='Contact')
    empployee_treeview.heading('employment_type',text='Employment Type')
    empployee_treeview.heading('education',text='Education')
    empployee_treeview.heading('work_shift',text='Work Shift')
    empployee_treeview.heading('address',text='Address')
    empployee_treeview.heading('doj',text='Date of Joining')
    empployee_treeview.heading('salary',text='Salary')
    empployee_treeview.heading('usertype',text='User Type')

    empployee_treeview.column('empID',width=60)
    empployee_treeview.column('name',width=140)
    empployee_treeview.column('email',width=180)
    empployee_treeview.column('gender',width=80)
    empployee_treeview.column('contact',width=100)
    empployee_treeview.column('dob',width=100)
    empployee_treeview.column('employment_type',width=120)
    empployee_treeview.column('education',width=120)
    empployee_treeview.column('work_shift',width=120)
    empployee_treeview.column('address',width=200)
    empployee_treeview.column('doj',width=100)
    empployee_treeview.column('salary',width=140)
    empployee_treeview.column('usertype',width=120)


    detail_frame=Frame(employee_frame,bg='white')
    detail_frame.place(x=30,y=280)

    empID_label=Label(detail_frame,text='EmpID',font=('times new roman',12),bg='white')
    empID_label.grid(row=0,column=0,padx=20,pady=10,sticky='w')
    empID_entry=Entry(detail_frame,font=('times new roman',12),bg='lightyellow')
    empID_entry.grid(row=0,column=1,padx=20,pady=10)

    name_label=Label(detail_frame,text='Name',font=('times new roman',12),bg='white')
    name_label.grid(row=0,column=2,padx=20,pady=10,sticky='w')
    name_entry=Entry(detail_frame,font=('times new roman',12),bg='lightyellow')
    name_entry.grid(row=0,column=3,padx=20,pady=10)
    

    email_label=Label(detail_frame,text='Email',font=('times new roman',12),bg='white')
    email_label.grid(row=0,column=4,padx=20,pady=10)
    email_entry=Entry(detail_frame,font=('times new roman',12),bg='lightyellow')
    email_entry.grid(row=0,column=5,padx=20,pady=10,sticky='w')

    gender_label=Label(detail_frame,text='Gender',font=('times new roman',12),bg='white')
    gender_label.grid(row=1,column=0,padx=20,pady=10,sticky='w')

    gender_combobox=ttk.Combobox(detail_frame,values=('Male','Female'),font=('times new roman',12),width=18,state='readonly')
    gender_combobox.set('Select Gender')
    gender_combobox.grid(row=1,column=1)

    dob_label=Label(detail_frame,text='Date of Birth',font=('times new roman',12),bg='white')
    dob_label.grid(row=1,column=2,padx=20,pady=10,sticky='w')

    dob_date_entry=DateEntry(detail_frame,font=('times new roman',12),width=18,state='readonly',date_pattern='dd/mm/yyyy')
    dob_date_entry.grid(row=1,column=3,)
    
    
    contact_label=Label(detail_frame,text='Contact',font=('times new roman',12),bg='white')
    contact_label.grid(row=1,column=4,padx=20,pady=10)
    contact_entry=Entry(detail_frame,font=('times new roman',12),bg='lightyellow')
    contact_entry.grid(row=1,column=5, padx=20,pady=10,sticky='w')


    employment_type_label=Label(detail_frame,text='Employment Type',font=('times new roman',12),bg='white')
    employment_type_label.grid(row=2,column=0,padx=20,pady=10,sticky='w')

    employment_type_combobox=ttk.Combobox(detail_frame,values=('Full Time','Part Time','Casual','Contract'),font=('times new roman',12),width=18,state='readonly')
    employment_type_combobox.set('Select Type')
    employment_type_combobox.grid(row=2,column=1)


    education_label=Label(detail_frame,text='Education',font=('times new roman',12),bg='white')
    education_label.grid(row=2,column=2,padx=20,pady=10,sticky='w')
    education_level=["PHD","Masters","Barchelors","Diploma"]
    education_combobox=ttk.Combobox(detail_frame,values=education_level,font=('times new roman',12),width=18,state='readonly')
    education_combobox.set('Select Education Level')
    education_combobox.grid(row=2,column=3)

    
    work_shift_label=Label(detail_frame,text='Work Shift',font=('times new roman',12),bg='white')
    work_shift_label.grid(row=2,column=4,padx=20,pady=10,sticky='w')

    work_shift_combobox=ttk.Combobox(detail_frame,values=('Morning','Evening','Night'),font=('times new roman',12),width=18,state='readonly')
    work_shift_combobox.set('Select Work Shift')
    work_shift_combobox.grid(row=2,column=5)

    address_label=Label(detail_frame,text='Address',font=('times new roman',12),bg='white')
    address_label.grid(row=3,column=0,padx=20,pady=10,sticky='w')
    address_text=Text(detail_frame,width=20,height=3,font=('times new roman',12),bg='lightyellow')
    address_text.grid(row=3,column=1,padx=20,pady=10,sticky='w')


    doj_label=Label(detail_frame,text='Date of Joining',font=('times new roman',12),bg='white')
    doj_label.grid(row=3,column=2,padx=20,pady=10,sticky='w')

    doj_date_entry=DateEntry(detail_frame,font=('times new roman',12),width=18,state='readonly',date_pattern='dd/mm/yyyy')
    doj_date_entry.grid(row=3,column=3,)

    
    usertype_label=Label(detail_frame,text='User Type',font=('times new roman',12),bg='white')
    usertype_label.grid(row=4,column=2,padx=20,pady=10,sticky='w')

    usertype_combobox=ttk.Combobox(detail_frame,values=('Admin','Employee'),font=('times new roman',12),width=18,state='readonly')
    usertype_combobox.set('Select User Type')
    usertype_combobox.grid(row=4,column=3)

     
    salary_label=Label(detail_frame,text='Salary',font=('times new roman',12),bg='white')
    salary_label.grid(row=3,column=4,padx=20,pady=10)
    salary_entry=Entry(detail_frame,font=('times new roman',12),bg='lightyellow')
    salary_entry.grid(row=3,column=5, padx=20,pady=10,sticky='w')

     
    password_label=Label(detail_frame,text='Password',font=('times new roman',12),bg='white')
    password_label.grid(row=4,column=4,padx=20,pady=10,sticky='w')
    password_entry=Entry(detail_frame,font=('times new roman',12),bg='lightyellow')
    password_entry.grid(row=4,column=5, padx=20,pady=10,sticky='w')

    # Add button frame and buttons at the end of employee_form
    button_frame = Frame(employee_frame, bg='white')
    button_frame.place(x=180, y=500)

    add_button = Button(button_frame, text='Add', font=('times new roman',12), width=10, cursor='hand2', fg='white', bg='#0f4d7d', command=lambda:add_employee(empID_entry.get(), name_entry.get(), email_entry.get(), gender_combobox.get(), dob_date_entry.get(), contact_entry.get(), employment_type_combobox.get(), education_combobox.get(), work_shift_combobox.get(), address_text.get(1.0,END), doj_date_entry.get(), salary_entry.get(), usertype_combobox.get(), password_entry.get(), empployee_treeview))
    add_button.grid(row=0, column=0, padx=20)

    update_button = Button(button_frame, text='Update', font=('times new roman',12), width=10, cursor='hand2', fg='white', bg='#0f4d7d', command=lambda:update_employee(empID_entry.get(), name_entry.get(), email_entry.get(), gender_combobox.get(), dob_date_entry.get(), contact_entry.get(), employment_type_combobox.get(), education_combobox.get(), work_shift_combobox.get(), address_text.get(1.0,END), doj_date_entry.get(), salary_entry.get(), usertype_combobox.get(), password_entry.get()))
    update_button.grid(row=0, column=1, padx=20)

    delete_button = Button(button_frame, text='Delete', font=('times new roman',12), width=10, cursor='hand2', fg='white', bg='#0f4d7d', command=lambda:delete_employee(empID_entry.get()))
    delete_button.grid(row=0, column=2, padx=20)

    clear_button = Button(button_frame, text='Clear', font=('times new roman',12), width=10, cursor='hand2', fg='white', bg='#0f4d7d', command=lambda:clear_fields([empID_entry, name_entry, email_entry, gender_combobox, dob_date_entry, contact_entry, employment_type_combobox, education_combobox, work_shift_combobox, address_text, doj_date_entry, salary_entry, usertype_combobox, password_entry]))
    clear_button.grid(row=0, column=3, padx=20)

    def search_employee():
        search_by = search_combobox.get()
        search_value = search_entry.get()
        if search_by == 'Search By' or search_value == '':
            messagebox.showerror('Error', 'Please select a search type and enter a value')
            return
        column_map = {'ID': 'empID', 'Name': 'name', 'Email': 'email'}
        column = column_map.get(search_by)
        if not column:
            messagebox.showerror('Error', 'Invalid search type')
            return
        results = session.query(Employee).filter(getattr(Employee, column).like(f'%{search_value}%')).all()
        empployee_treeview.delete(*empployee_treeview.get_children())
        for emp in results:
            empployee_treeview.insert('', 'end', values=(emp.empID, emp.name, emp.email, emp.gender, emp.dob, emp.contact, emp.employment_type, emp.education, emp.work_shift, emp.address, emp.doj, emp.salary, emp.usertype))
            # Show details in text box
            address_text.delete(1.0, END)
            address_text.insert(END, emp.address)
            name_entry.delete(0, END)
            name_entry.insert(0, emp.name)
            email_entry.delete(0, END)
            email_entry.insert(0, emp.email)
            empID_entry.delete(0, END)
            empID_entry.insert(0, emp.empID)
            gender_combobox.set(emp.gender)
            dob_date_entry.set_date(emp.dob)
            contact_entry.delete(0, END)
            contact_entry.insert(0, emp.contact)
            employment_type_combobox.set(emp.employment_type)
            education_combobox.set(emp.education)
            work_shift_combobox.set(emp.work_shift)
            doj_date_entry.set_date(emp.doj)
            salary_entry.delete(0, END)
            salary_entry.insert(0, emp.salary)
            usertype_combobox.set(emp.usertype)
            password_entry.delete(0, END)
            password_entry.insert(0, emp.password)
            break  # Show only the first match in the text boxes

    search_button.config(command=search_employee)

    def show_all_employees():
        empployee_treeview.delete(*empployee_treeview.get_children())
        all_emps = session.query(Employee).all()
        for emp in all_emps:
            empployee_treeview.insert('', 'end', values=(emp.empID, emp.name, emp.email, emp.gender, emp.dob, emp.contact, emp.employment_type, emp.education, emp.work_shift, emp.address, emp.doj, emp.salary, emp.usertype))

    show_all_button.config(command=show_all_employees)
    # Load all employees when the form opens
    show_all_employees()

def authenticate_employee(username, password):
    try:
        employee = session.query(Employee).filter_by(email=username, password=password).first()
        return employee is not None
    except Exception as e:
        return False

def seed_employees():
    employees = [
        Employee(name='Alice Smith', email='alice@example.com', gender='Female', dob='01/01/1990', contact='1234567890', employment_type='Full Time', education='Masters', work_shift='Morning', address='123 Main St', doj='01/01/2020', salary='50000', usertype='Employee', password='alice123'),
        Employee(name='Bob Johnson', email='bob@example.com', gender='Male', dob='02/02/1985', contact='2345678901', employment_type='Part Time', education='Barchelors', work_shift='Evening', address='456 Oak St', doj='02/02/2021', salary='40000', usertype='Employee', password='bob123'),
        Employee(name='Carol Lee', email='carol@example.com', gender='Female', dob='03/03/1992', contact='3456789012', employment_type='Contract', education='Diploma', work_shift='Night', address='789 Pine St', doj='03/03/2022', salary='45000', usertype='Employee', password='carol123'),
        Employee(name='David Kim', email='david@example.com', gender='Male', dob='04/04/1988', contact='4567890123', employment_type='Full Time', education='PHD', work_shift='Morning', address='321 Maple St', doj='04/04/2023', salary='60000', usertype='Employee', password='david123'),
        Employee(name='Eva Brown', email='eva@example.com', gender='Female', dob='05/05/1995', contact='5678901234', employment_type='Casual', education='Masters', work_shift='Evening', address='654 Cedar St', doj='05/05/2024', salary='35000', usertype='Employee', password='eva123'),
    ]
    session.add_all(employees)
    session.commit()

# Call this function once to seed the database
# seed_employees()















