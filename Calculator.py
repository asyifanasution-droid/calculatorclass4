import streamlit as st

st.title("Kalkulator Sederhana")

# Input angka
num1 = st.number_input("Masukkan angka pertama:", value=0.0)
num2 = st.number_input("Masukkan angka kedua:", value=0.0)

# Pilihan operasi
operation = st.selectbox(
    "Pilih operasi:",
    ["Penjumlahan (+)", "Pengurangan (-)", "Perkalian (*)", "Pembagian (/)"]
)

# Tombol hitung
if st.button("Hitung"):
    if operation == "Penjumlahan (+)":
        result = num1 + num2
    elif operation == "Pengurangan (-)":
        result = num1 - num2
    elif operation == "Perkalian (*)":
        result = num1 * num2
    elif operation == "Pembagian (/)":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Pembagian dengan nol!"

    st.success(f"Hasil: {result}")
