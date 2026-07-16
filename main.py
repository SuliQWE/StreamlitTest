from tokenize import Number
import random
import  streamlit as st
import pandas as pd
from colorama.ansitowin32 import winterm
from numpy.f2py.crackfortran import word_pattern
from watchdog.watchmedo import command

# # выводит заголовок
# st.title("First Project")
#
#
# # выводит команду
# st.write('Write Object')
# st.write(3)
# st.write([1,2,3,4,5])
# st.write({"name": "Sulaiman"})
#
# # выводит текстом
# st.text('Write Object')
# st.text(3)
# st.text([1,2,3,4,5])
# st.text({"name": "Sulaiman"})
#
#
# st.title('Input Command')
#
# st.number_input('age', min_value=5, max_value=65, step=3)
# st.text_input('Input Command')
# st.file_uploader('Upload File')
# select = st.selectbox('rating: ',[1,2,3,4,5])
# st.write('Your rating is ', select)
# if st.button('Click Me'):
#     st.success("Thank's")
#     st.error("Thank's")
#
#
# st.title('Input Data')
# name = st.text_input('Name:', max_chars=30)
# age = st.number_input('Age:', min_value=5, max_value=65, step=3)
# course = st.selectbox('Course:', ['English', 'It', 'Math'])
#
# if st.button('Send'):
#     st.success('Ok')
#     st.write('Your Data:')
#     st.write('Name:', name)
#     st.write('Age:', age)
#     st.write('Course:', course)

with st.sidebar:
    st.header('Pages')
    v = st.radio('Choices', ['Palindrom','Calculator','Game','Plan'])

if v == 'Main':
    st.write('Main Page')
elif v == 'Plan':
    st.write('Plan Page')
    n = st.number_input('cash:', step=100)
    if st.button('Pay'):
        st.success('Success!')
if v == 'Calculator':
    st.write('Calculator Page')
    num1 = st.number_input("Первое число")
    num2 = st.number_input("Второе число")
    operation = st.selectbox(
        "Выберите операцию",
        ("+", "-", "*", "/")
    )

    if st.button("Посчитать"):
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Ошибка: деление на 0"
        st.write("Результат:", result)

if v == 'Palindrom':
    st.write('Palindrom Page')
    word = st.text_input("напиши слово :")
    clear_word = word.replace(" ", "").lower()
    if clear_word == clear_word[::-1]:
        st.success("it's Palindrom")
    else:
        st.success("it's not Palindrom")

if v == 'Game':
    st.write('Game Page')
    if "secret_number" not in st.session_state:
        st.session_state.secret_number = random.randint(1, 10)
    if "secret_number" in st.session_state:
        st.session_state.number = st.number_input("введите число", step=1,min_value=1,max_value=10)
        if st.button("Проверить"):
            if st.session_state.number == st.session_state.secret_number:
                st.success("Вы угадали")
            else:
                st.error("Вы не угадали")




