import sqlite3 as sq
db=sq.connect(r'C:\Users\sandhyahari\PycharmProjects\PythonProject\.venv\management.db')
cur=db.cursor()
# query="""create table student
# (
# sid integer primary key AutoIncrement,
# sname text not null,
# phno integer unique not null check(length(phno)=10),
# dob date not null,
# gender varchar(10) not null,
# address text not null,
# photo blob not null)"""
# cur.execute(query)


import streamlit as st
def login():
    user_name=st.text_input('USER_NAME')
    password=st.text_input('PASSWORD',type='password')
    login=st.button('LOGIN',type='primary')
    if login:
        if user_name=='admin' and password=='Admin@123':
            st.session_state.is_logged=True
            st.success('login successful')
            st.rerun()
def add():
    name=st.text_input('Enetr your name:')
    phno=st.number_input('Enter your phone number:',min_value=0)
    dob=st.date_input('choose the date:')
    gender=st.radio('choose your gender',['Male','Female'])
    address=st.text_area('Enter your address:')
    photo=st.file_uploader('Upload your photo',type=['jpg','png','svg','img'])
    insert=st.button('INSERT',type='primary')
    if insert:
        query="insert into student (sname,phno,dob,gender,address,photo) values (?,?,?,?,?,?)"
        photo_binary=photo.read()
        cur.execute(query,(name,phno,dob,gender,address,photo_binary))
        db.commit()
        st.success('Inserted successfully')
def update_name():
    nm = st.text_input('Enter the new name:')
    id = st.number_input('Enter the id:', min_value=0)
    update = st.button('UPDATE', type='primary')
    if update:
        code = "update student set sname=? where sid=?"
        cur.execute(code, (nm, id))
        db.commit()
        st.success('Updated successfully')
def update_phno():
    pn = st.number_input('Enter the new phone number:', min_value=0)
    id = st.number_input('Enter the id:', min_value=0)
    update = st.button('UPDATE', type='primary')
    if update:
        code = "update student set phno=? where sid=?"
        cur.execute(code, (pn, id))
        db.commit()
        st.success('Updated successfully')
def update_dob():
    dob = st.date_input('choose the new date:')
    id = st.number_input('Enter the id:', min_value=0)
    update = st.button('UPDATE', type='primary')
    if update:
        code = "update student set dob=? where sid=?"
        cur.execute(code, (dob, id))
        db.commit()
        st.success('Updated successfully')
def update_gender():
    gender = st.radio('choose your gender', ['Male', 'Female'])
    id = st.number_input('Enter the id:', min_value=0)
    update = st.button('UPDATE', type='primary')
    if update:
        code = "update student set gender=? where sid=?"
        cur.execute(code, (gender, id))
        db.commit()
        st.success('Updated successfully')
def update_address():
    address = st.text_area('enter your new address:')
    id = st.number_input('Enter the id:', min_value=0)
    update = st.button('UPDATE', type='primary')
    if update:
        code = "update student set address=? where sid=?"
        cur.execute(code, (address, id))
        db.commit()
        st.success('Updated successfully')
def update_photo():
    photo = st.file_uploader('Upload your new photo:', type=['jpg', 'png', 'svg', 'img'])
    id = st.number_input('Enter the id:', min_value=0)
    update = st.button('UPDATE', type='primary')
    if update:
        code = "update student set photo=? where sid=?"
        photo_binary = photo.read()
        cur.execute(code, (photo_binary, id))
        db.commit()
        st.success('Updated successfully')
def update():
    list=['name','phonenumber','dob','gender','address','photo']
    op=st.radio('CHOOSE',list)
    if op=='name':
        update_name()
    elif op=='phonenumber':
        update_phno()
    elif op=='dob':
        update_dob()
    elif op=='gender':
        update_gender()
    elif op=='address':
        update_address()
    elif op=='photo':
        update_photo()
def remove():
    id = st.number_input('Enter the id to remove:', min_value=0)
    delete=st.button('DELETE',type='primary')
    if delete:
        code="delete from student where sid=?"
        cur.execute(code,(id,))
        db.commit()
        st.success('Deleted successfully')



if 'is_logged' not in st.session_state:
    st.session_state.is_logged=False

if st.session_state.is_logged:
    menu=['add a student','remove the student','update the student','display the student']
    option=st.radio('CHOOSE',menu)
    if option=='add a student':
        add()
    elif option==('update the student'):
        update()
    elif option=='remove the student':
        remove()
else:
    login()