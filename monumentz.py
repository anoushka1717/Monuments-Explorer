from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
con = sqlite3.connect("arche.db")
cur = con.cursor()
monument_images={
    "Taj mahal": "tajmahal.png","Angkor Wat": "angkor wat.png","Pyramid of Giza": "pyramidofgiza.png",
    "Colosseum": "colosseum.png","Machu Picchu": "machu picchu.png",
    "The Great Wall of China": "greatwallofchina.png","Petra": "petra.png"}
status=True
cur.execute('create table if not exists monument(id INTEGER PRIMARY KEY AUTOINCREMENT,monument TEXT,country TEXT,city TEXT,year TEXT,dynasty TEXT,unesco TEXT)')
con.commit()
cur.execute('create table if not exists admin(username TEXT,password TEXT)')
cur.execute('select * from admin')
data=cur.fetchone()
print(data)
if data is None:
    cur.execute('insert into admin(username,password) values(?,?)',('glacierbyte','river17'))
    con.commit()
    cur.execute('create table if not exists user(id INTEGER PRIMARY KEY AUTOINCREMENT,username text unique,password text)')
admin_access=False
def save():
     if admin_access==False:
        messagebox.showinfo('Access Denied','Only admins can save information')
        return
     u=e1.get()
     v=e2.get()
     w=e3.get()
     x=e4.get()
     y=e5.get()
     z=e6.get()
     if u== "":
         messagebox.showerror("Error", "Enter Monument Name")
         return
     cur.execute('insert into monument(monument,country,city,year,dynasty,unesco) values(?,?,?,?,?,?)',(u,v,w,x,y,z))
     con.commit()
     clear()
     display()
     messagebox.showinfo("Success", "Record Saved")
def display():
    if 'tree' in globals() and tree.winfo_exists():
            for item in tree.get_children():
                tree.delete(item)
            cur.execute("select * from monument")
            datt= cur.fetchall()
            for rows in datt:
                tree.insert("", END, values=rows)
def clear():
    e1.delete(0, END)
    e2.delete(0, END)
    e3.delete(0, END)
    e4.delete(0, END)
    e5.delete(0, END)
    e6.delete(0, END)
def delete():
    if not admin_access:
        messagebox.showerror("Access Denied","Only Admin Can Delete Records")
        return
    sel= tree.selection()
    if  not sel:
        messagebox.showerror("Error","Select a Record")
        return
    k=tree.item(sel)["values"][0]
    print(k)
    cur.execute("delete from monument where id=?",(k,))
    con.commit()
    display()
    messagebox.showinfo("Success", "Record Deleted")
def getdata(event):
    sel= tree.focus()
    if sel == "":
        return
    k=tree.item(sel, "values")
    if not k:
        return
    clear()
    e1.insert(0, k[1])
    e2.insert(0,k[2])
    e3.insert(0, k[3])
    e4.insert(0, k[4])
    e5.insert(0, k[5])
    e6.insert(0, k[6])
def admin_login():
    global e10,e11,d
    d=Tk()
    def show():
        global status
        if status:
            e11.config(show='')
            b10.config(text='Hide')
            status=False
        else:
            e11.config(show='*')
            b10.config(text='Show')
            status=True
    d.title("Admin Login")
    d.geometry("400x300")
    l10=Label(d, text="Username")
    l10.place(x=50,y=50)
    e10=Entry(d)
    e10.place(x=150,y=50)
    l11=Label(d,text="Password")
    l11.place(x=50,y=100)
    e11= Entry(d,show="*")
    e11.place(x=150,y=100)
    b7=Button(d,text="Login",width=15,command=check)
    b7.place(x=130,y=220)
    b10=Button(d,text="Show",width=15,command=show)
    b10.place(x=130,y=160)
    i=e10.get()
    j=e11.get()
def check():
    i=e10.get()
    j=e11.get()
    global admin_access
    cur.execute("select * from admin where username=? and password=?",(i,j))
    dats=cur.fetchone()
    print(dats)
    if (not i=='' or  not j==''):
        if dats:
            admin_access=True
            status_lbl.config(text='Admin Logged In',fg='green')
            messagebox.showinfo('Success','Admin Login successful')
            d.destroy()
        else:
            messagebox.showinfo('Error','Invalid Username or Password')
    else:
        messagebox.showinfo('Error','All information required')
def reg():
    c=Tk()
    def show():
        global status
        if status:
            e8.config(show='')
            e9.config(show='')
            b67.config(text='Hide')
            status=False
        else:
            e8.config(show='*')
            e9.config(show='*')
            b67.config(text='Show')
            status=True
    b67=Button(c,text="Show",width=15,command=show)
    b67.place(x=65,y=225)
    c.title("User Registration")
    c.geometry("500x300")
    l7=Label(c,text="Username")
    l7.place(x=50,y=50)
    e7=Entry(c)
    e7.place(x=170,y=50)
    l8=Label(c,text="Password")
    l8.place(x=50,y=100)
    e8=Entry(c, show="*")
    e8.place(x=170,y=100)
    l9=Label(c,text="Confirm Password")
    l9.place(x=50,y=150)
    e9= Entry(c,show="*")
    e9.place(x=170,y=150)
    def register():
            r=e7.get()
            s=e8.get()
            t=e9.get()
            if r=='' or s=='' or t=='':
               messagebox.showerror("Error","Enter all information")
               return
            if s!=t:
               messagebox.showerror("Error","Passwords Do Not Match")
               return
            try:
               cur.execute("insert into user(username,password) values(?,?)",(r,s))
               con.commit()
               messagebox.showinfo("Success","Registration Successful")
               c.destroy()
            except sqlite3.IntegrityError:
               messagebox.showerror("Error","Username Already Exists")
    b6=Button(c,text="Register",width=15,command=register)
    b6.place(x=200,y=225)
a= Tk()
def view():
        global tree
        b=Toplevel()
        b.title('records')
        global tree
        tree= ttk.Treeview(b)
        tree.bind("<<TreeviewSelect>>",show_image)
        img_label=Label(b)
        img_label.pack(side=RIGHT,padx=20)
        tree.tag_configure("odd",background="#f5f5f5")
        tree.tag_configure("even",background="white")
        tree["columns"] = ("ID","Name","Country","City","Year","Dynasty","UNESCO")
        tree.column("#0", width=0,stretch=False)
        tree.column("#1", width=60,anchor='center')
        tree.column("#2", width=220,anchor='center')
        tree.column("#3", width=150,anchor='center')
        tree.column("#4", width=150,anchor='center')
        tree.column("#5", width=100,anchor='center')
        tree.column("#6", width=150,anchor='center')
        tree.column("#7", width=100,anchor='center')
        tree.heading("#0", text="")
        tree.heading("#1", text="ID")
        tree.heading("#2", text="Monument Name")
        tree.heading("#3", text="Country")
        tree.heading("#4", text="City")
        tree.heading("#5", text="Built Year")
        tree.heading("#6", text="Dynasty")
        tree.heading("#7", text="UNESCO")
        tree.bind("<ButtonRelease-1>", getdata)
        display()
        tree.pack()
        def search_monument():
                 keyword = search_var.get()
                 tree.delete(*tree.get_children())
                 cur.execute("SELECT * FROM monument WHERE monument LIKE ? OR country LIKE ?",('%' + keyword + '%', '%' + keyword + '%'))
                 rows = cur.fetchall()
                 for row in rows:
                     tree.insert("", END, values=row)
        def view_data():
            tree.delete(*tree.get_children())
            cur.execute("SELECT * FROM monument")
            rows = cur.fetchall()
            for row in rows:
                tree.insert("", END, values=row)
        search_var = StringVar()
        ab=Frame(b)
        ab.pack(fill='x',padx=10,pady=5)
        tf=Frame(b)
        tf.pack(fill='both',expand=True,padx=10,pady=5)
        Label(b, text="Search Monument").pack(side='left',padx=5)
        Entry(b, textvariable=search_var, width=30).pack(side='left',padx=5)
        ttk.Button(b, text="Search", command=search_monument).pack(side='left',padx=5)
        ttk.Button(b, text="Show All", command=view_data).pack(side='left',padx=5)
def show_image(event):
    selected = tree.focus()
    if not selected:
        return
    data = tree.item(selected)["values"]
    monument_name = data[1]  
    if monument_name in monument_images:
        img = PhotoImage(file=monument_images[monument_name])
        img = img.subsample(2, 2)
        img_label.config(image=img)
        img_label.image = img
        img_label.lift()
img_label=Label(a)
img_label.place(x=800,y=50)
a.title("Historical Monuments Explorer")
a.geometry("1100x650")
phimg=PhotoImage(file='D:/Users/downloads/image.png')
l=Label(a,image=phimg)
l.pack()
l1=Label(a,text="Monument Name")
l1.place(x=320,y=50)
l2=Label(a,text="Country")
l2.place(x=320,y=100)
l3=Label(a,text="City")
l3.place(x=320,y=150)
l4=Label(a,text="Built Year")
l4.place(x=320,y=200)
l5=Label(a,text="Dynasty")
l5.place(x=320,y=250)
l6=Label(a,text="UNESCO Status")
l6.place(x=320,y=300)
e1 = Entry(a,width=30)
e2 = Entry(a,width=30)
e3 = Entry(a,width=30)
e4 = Entry(a,width=30)
e5 = Entry(a,width=30)
e6 = Entry(a,width=30)
e1.place(x=460,y=50)
e2.place(x=460,y=100)
e3.place(x=460,y=150)
e4.place(x=460,y=200)
e5.place(x=460,y=250)
e6.place(x=460,y=300)
b1=Button(a,text="Save",width=15,command=save)
b1.place(x=50,y=400)
b2=Button(a,text="Delete",width=15,command=delete)
b2.place(x=250,y=400)
b3=Button(a,text="Clear",width=15,command=clear)
b3.place(x=450,y=400)
b4=Button(a,text="Admin Login",width=15,command=admin_login)
b4.place(x=650,y=400)
b5=Button(a,text='Register',width=15,command=reg)
b5.place(x=850,y=400)
status_lbl = Label(a,text="Not Logged In",fg="red")
status_lbl.place(x=660,y=365)
b8=Button(a,text='View',width=20,height=2,font=("Segoe UI Emoji",12),command=view)
b8.place(x=450,y=475)




