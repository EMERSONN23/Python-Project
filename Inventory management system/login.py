from tkinter import *
from tkinter import messagebox
from employees import authenticate_employee

def login_window():
    login_root = Tk()
    login_root.title('Login')
    login_root.geometry('400x300')
    login_root.resizable(0,0)
    login_root.config(bg='white')

    Label(login_root, text='Login', font=('times new roman', 20, 'bold'), bg='white').pack(pady=20)

    frame = Frame(login_root, bg='white')
    frame.pack(pady=10)

    Label(frame, text='Username:', font=('times new roman', 14), bg='white').grid(row=0, column=0, padx=10, pady=10, sticky='e')
    username_entry = Entry(frame, font=('times new roman', 14), bg='lightyellow')
    username_entry.grid(row=0, column=1, padx=10, pady=10)

    Label(frame, text='Password:', font=('times new roman', 14), bg='white').grid(row=1, column=0, padx=10, pady=10, sticky='e')
    password_entry = Entry(frame, font=('times new roman', 14), bg='lightyellow', show='*')
    password_entry.grid(row=1, column=1, padx=10, pady=10)

    def authenticate():
        username = username_entry.get()
        password = password_entry.get()
        if username == '' or password == '':
            messagebox.showerror('Error', 'All fields are required', parent=login_root)
        elif username == 'admin' and password == 'admin':
            messagebox.showinfo('Success', 'Admin Login Successful', parent=login_root)
            login_root.destroy()
            import Dashboard
            Dashboard.main_dashboard()
        elif authenticate_employee(username, password):
            messagebox.showinfo('Success', 'Employee Login Successful', parent=login_root)
            login_root.destroy()
            import Dashboard
            Dashboard.main_dashboard()
        else:
            messagebox.showerror('Error', 'Invalid username or password', parent=login_root)

    Button(login_root, text='Login', font=('times new roman', 14, 'bold'), bg='#327c9e', fg='white', command=authenticate).pack(pady=20)

    login_root.mainloop()

if __name__ == '__main__':
    login_window()
