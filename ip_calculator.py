import streamlit as st

st.title("IP Calculator Mahasiswa")

nama = st.text_input("Nama Mahasiswa")
jumlah_mk = st.number_input("Jumlah Mata Kuliah", min_value=1, step=1)

mk = []
nh = []
na = []

for i in range(int(jumlah_mk)):
    mk.append(st.text_input(f"Nama Mata Kuliah {i+1}", key=f"mk{i}"))
    nilai = st.number_input(f"Nilai Mata Kuliah {i+1}", 0.0, 100.0, key=f"nilai{i}")

    if nilai >= 81:
        huruf, angka = "A", 4.0
    elif nilai >= 76:
        huruf, angka = "A-", 3.7
    elif nilai >= 72:
        huruf, angka = "B+", 3.3
    elif nilai >= 68:
        huruf, angka = "B", 3.0
    elif nilai >= 64:
        huruf, angka = "B-", 2.7
    elif nilai >= 60:
        huruf, angka = "C+", 2.3
    elif nilai >= 56:
        huruf, angka = "C", 2.0
    elif nilai >= 41:
        huruf, angka = "D", 1.0
    else:
        huruf, angka = "E", 0.0

    nh.append(huruf)
    na.append(angka)

if st.button("Hitung IP"):

    ip = sum(na) / len(na)

    output = f"\nNama Mahasiswa\t\t: {nama}\n"
    output += "-" * 58 + "\n"
    output += "{:<25} {:^15} {:^10}\n".format("Nama Mata Kuliah", "Huruf Mutu", "Angka Mutu")
    output += "-" * 58 + "\n"

    for i in range(len(mk)):
        output += "{:<25} {:^15} {:^10.2f}\n".format(mk[i], nh[i], na[i])

    output += "-" * 58 + "\n"
    output += f"IP\t\t\t: {ip:.2f}"

    st.code(output)