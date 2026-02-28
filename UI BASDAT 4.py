import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import sqlite3

# Fungsi untuk menampilkan gambar
def show_image():
    img = Image.open("C:/Users/User/Downloads/KHITAN EXPRESS/1.png")  # Ganti dengan path gambar yang sesuai
    img = img.resize((300, 300))  # Resize gambar jika perlu
    img_tk = ImageTk.PhotoImage(img)

    label_image.config(image=img_tk)
    label_image.image = img_tk

# Fungsi untuk menghubungkan ke database
def connect_db():
    conn = sqlite3.connect('khitan_express.db')  # Nama database
    return conn

# Fungsi untuk menambah data ke database
def add_data():
    name = entry_name.get()
    age = entry_age.get()

    if name and age:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO pasien (name, age) VALUES (?, ?)", (name, age))
        conn.commit()
        conn.close()
        messagebox.showinfo("Sukses", "Data berhasil ditambahkan!")
        clear_entries()
        show_data()
    else:
        messagebox.showwarning("Peringatan", "Isi semua kolom!")

# Fungsi untuk menampilkan data pasien dari database
def show_data():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pasien")
    records = cursor.fetchall()
    conn.close()

    listbox.delete(0, tk.END)
    for record in records:
        listbox.insert(tk.END, f"ID: {record[0]} | Nama: {record[1]} | Umur: {record[2]}")

# Fungsi untuk menghapus data pasien dari database
def delete_data():
    try:
        selected = listbox.curselection()[0]
        selected_data = listbox.get(selected)
        selected_id = selected_data.split("|")[0].split(":")[1].strip()

        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM pasien WHERE id=?", (selected_id,))
        conn.commit()
        conn.close()

        listbox.delete(selected)
        messagebox.showinfo("Sukses", "Data berhasil dihapus!")
    except IndexError:
        messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus.")

# Fungsi untuk membersihkan entry fields
def clear_entries():
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)

# Membuat tabel database jika belum ada
def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pasien (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER
    )""")
    conn.commit()
    conn.close()

# Inisialisasi jendela utama
root = tk.Tk()
root.title("UI KHITAN EXPRESS")

# Menampilkan gambar pada UI
label_image = tk.Label(root)
label_image.pack(pady=20)

# Tombol untuk menampilkan gambar
btn_show_image = tk.Button(root, text="Tampilkan Gambar", command=show_image, width=30)
btn_show_image.pack(pady=10)

# Entry untuk nama dan umur
frame_entries = tk.Frame(root)
frame_entries.pack(pady=10)

label_name = tk.Label(frame_entries, text="Nama:")
label_name.grid(row=0, column=0, padx=5, pady=5)
entry_name = tk.Entry(frame_entries, width=20)
entry_name.grid(row=0, column=1, padx=5, pady=5)

label_age = tk.Label(frame_entries, text="Umur:")
label_age.grid(row=1, column=0, padx=5, pady=5)
entry_age = tk.Entry(frame_entries, width=20)
entry_age.grid(row=1, column=1, padx=5, pady=5)

# Tombol untuk menambah data
btn_add = tk.Button(root, text="Tambah Data", command=add_data, width=30)
btn_add.pack(pady=10)

# Listbox untuk menampilkan data
listbox = tk.Listbox(root, width=50, height=10)
listbox.pack(pady=10)

# Tombol untuk menghapus data
btn_delete = tk.Button(root, text="Hapus Data", command=delete_data, width=30)
btn_delete.pack(pady=10)

# Menampilkan data pada awalnya
show_data()

# Membuat tabel pasien jika belum ada
create_table()

# Menjalankan aplikasi
root.mainloop()
