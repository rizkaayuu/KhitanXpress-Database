import psycopg2
import tkinter as tk
from tkinter import ttk, messagebox

# Koneksi ke Database PostgreSQL
def connect_db():
    try:
        conn = psycopg2.connect(
            dbname="khitanxpress",  # Ganti dengan nama database Anda
            user="postgres",         # Ganti dengan username PostgreSQL Anda
            password="desy181204",     # Ganti dengan password PostgreSQL Anda
            host="localhost",       # Ganti jika PostgreSQL berjalan di host lain
            port="5432"             # Default port PostgreSQL
        )
        return conn
    except Exception as e:
        messagebox.showerror("Koneksi Error", f"Tidak bisa konek ke database!\n{e}")
        return None

# Fungsi untuk Input Data Baru
def input_data():
    def save_data():
        id_pasien = entry_id_pasien.get()
        nama = entry_nama.get()
        tanggal_lahir = entry_tanggal_lahir.get()
        no_telepon = entry_no_telepon.get()
        alamat = entry_alamat.get()
        
        if not id_pasien or not nama or not tanggal_lahir or not no_telepon or not alamat:
            messagebox.showwarning("Input Error", "Semua kolom harus diisi!")
            return
        
        try:
            conn = connect_db()
            if not conn:
                return
            cur = conn.cursor()
            cur.execute("INSERT INTO pasien (id_pasien, nama_pasien, tanggal_lahir, no_telepon, alamat) VALUES (%s, %s, %s, %s, %s)",
                        (id_pasien, nama, tanggal_lahir, no_telepon, alamat))
            conn.commit()
            cur.close()
            conn.close()
            messagebox.showinfo("Sukses", "Data berhasil ditambahkan!")
            input_window.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menambahkan data:\n{e}")
    
    input_window = tk.Toplevel(root)
    input_window.title("Input Data Baru")
    
    tk.Label(input_window, text="ID Pasien").grid(row=0, column=0, padx=10, pady=5)
    entry_id_pasien = tk.Entry(input_window)
    entry_id_pasien.grid(row=0, column=1, padx=10, pady=5)
    
    tk.Label(input_window, text="Nama Pasien").grid(row=1, column=0, padx=10, pady=5)
    entry_nama = tk.Entry(input_window)
    entry_nama.grid(row=1, column=1, padx=10, pady=5)
    
    tk.Label(input_window, text="Tanggal Lahir (YYYY-MM-DD)").grid(row=2, column=0, padx=10, pady=5)
    entry_tanggal_lahir = tk.Entry(input_window)
    entry_tanggal_lahir.grid(row=2, column=1, padx=10, pady=5)
    
    tk.Label(input_window, text="No Telepon").grid(row=3, column=0, padx=10, pady=5)
    entry_no_telepon = tk.Entry(input_window)
    entry_no_telepon.grid(row=3, column=1, padx=10, pady=5)
    
    tk.Label(input_window, text="Alamat").grid(row=4, column=0, padx=10, pady=5)
    entry_alamat = tk.Entry(input_window)
    entry_alamat.grid(row=4, column=1, padx=10, pady=5)
    
    btn_save = tk.Button(input_window, text="Simpan", command=save_data)
    btn_save.grid(row=5, column=0, columnspan=2, pady=10)

# Fungsi untuk Menghapus Data
def delete_data():
    def confirm_delete():
        selected_id = entry_id.get()
        if not selected_id:
            messagebox.showwarning("Input Error", "ID harus diisi!")
            return
        
        try:
            conn = connect_db()
            if not conn:
                return
            cur = conn.cursor()
            cur.execute("DELETE FROM pasien WHERE id_pasien = %s", (selected_id,))
            conn.commit()
            cur.close()
            conn.close()
            messagebox.showinfo("Sukses", "Data berhasil dihapus!")
            delete_window.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menghapus data:\n{e}")
    
    delete_window = tk.Toplevel(root)
    delete_window.title("Hapus Data")
    
    tk.Label(delete_window, text="ID Pasien").grid(row=0, column=0, padx=10, pady=5)
    entry_id = tk.Entry(delete_window)
    entry_id.grid(row=0, column=1, padx=10, pady=5)
    
    btn_delete = tk.Button(delete_window, text="Hapus", command=confirm_delete)
    btn_delete.grid(row=1, column=0, columnspan=2, pady=10)

# Fungsi untuk Update Data
def update_data():
    def fetch_data():
        selected_id = entry_id.get()
        if not selected_id:
            messagebox.showwarning("Input Error", "ID Pasien harus diisi!")
            return
        
        try:
            conn = connect_db()
            if not conn:
                return
            cur = conn.cursor()
            cur.execute("SELECT * FROM pasien WHERE id_pasien = %s", (selected_id,))
            row = cur.fetchone()
            cur.close()
            conn.close()
            
            if row:
                entry_new_name.delete(0, tk.END)
                entry_new_name.insert(0, row[1])
                entry_new_tanggal_lahir.delete(0, tk.END)
                entry_new_tanggal_lahir.insert(0, row[2])
                entry_new_no_telepon.delete(0, tk.END)
                entry_new_no_telepon.insert(0, row[3])
                entry_new_alamat.delete(0, tk.END)
                entry_new_alamat.insert(0, row[4])
            else:
                messagebox.showwarning("Data Tidak Ditemukan", "ID Pasien tidak ditemukan.")
        
        except Exception as e:
            messagebox.showerror("Error", f"Gagal mengambil data:\n{e}")
    
    def save_update():
        selected_id = entry_id.get()
        new_name = entry_new_name.get()
        new_tanggal_lahir = entry_new_tanggal_lahir.get()
        new_no_telepon = entry_new_no_telepon.get()
        new_alamat = entry_new_alamat.get()
        
        if not new_name or not new_tanggal_lahir or not new_no_telepon or not new_alamat:
            messagebox.showwarning("Input Error", "Semua kolom harus diisi!")
            return
        
        try:
            conn = connect_db()
            if not conn:
                return
            cur = conn.cursor()
            cur.execute("UPDATE pasien SET nama_pasien = %s, tanggal_lahir = %s, no_telepon = %s, alamat = %s WHERE id_pasien = %s",
                        (new_name, new_tanggal_lahir, new_no_telepon, new_alamat, selected_id))
            conn.commit()
            cur.close()
            conn.close()
            messagebox.showinfo("Sukses", "Data berhasil diperbarui!")
            update_window.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memperbarui data:\n{e}")
    
    update_window = tk.Toplevel(root)
    update_window.title("Update Data")
    
    tk.Label(update_window, text="ID Pasien").grid(row=0, column=0, padx=10, pady=5)
    entry_id = tk.Entry(update_window)
    entry_id.grid(row=0, column=1, padx=10, pady=5)
    
    tk.Button(update_window, text="Cari Data", command=fetch_data).grid(row=0, column=2, padx=10, pady=5)
    
    tk.Label(update_window, text="Nama Baru").grid(row=1, column=0, padx=10, pady=5)
    entry_new_name = tk.Entry(update_window)
    entry_new_name.grid(row=1, column=1, padx=10, pady=5)
    
    tk.Label(update_window, text="Tanggal Lahir Baru").grid(row=2, column=0, padx=10, pady=5)
    entry_new_tanggal_lahir = tk.Entry(update_window)
    entry_new_tanggal_lahir.grid(row=2, column=1, padx=10, pady=5)
    
    tk.Label(update_window, text="No Telepon Baru").grid(row=3, column=0, padx=10, pady=5)
    entry_new_no_telepon = tk.Entry(update_window)
    entry_new_no_telepon.grid(row=3, column=1, padx=10, pady=5)
    
    tk.Label(update_window, text="Alamat Baru").grid(row=4, column=0, padx=10, pady=5)
    entry_new_alamat = tk.Entry(update_window)
    entry_new_alamat.grid(row=4, column=1, padx=10, pady=5)
    
    btn_save = tk.Button(update_window, text="Simpan", command=save_update)
    btn_save.grid(row=5, column=0, columnspan=2, pady=10)

# Fungsi untuk Live Query
def live_query():
    def execute_query():
        query = entry_query.get()
        if not query:
            messagebox.showwarning("Input Error", "Query harus diisi!")
            return
        
        try:
            conn = connect_db()
            if not conn:
                return
            cur = conn.cursor()
            cur.execute(query)
            if query.lower().startswith("select"):
                rows = cur.fetchall()
                columns = [desc[0] for desc in cur.description]
                result_window = tk.Toplevel(root)
                result_window.title("Hasil Query")
                tree = ttk.Treeview(result_window, columns=columns, show="headings")
                for col in columns:
                    tree.heading(col, text=col)
                for row in rows:
                    tree.insert("", "end", values=row)
                tree.pack(fill="both", expand=True)
            else:
                conn.commit()
                messagebox.showinfo("Sukses", "Query berhasil dijalankan!")
            cur.close()
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menjalankan query:\n{e}")
    
    query_window = tk.Toplevel(root)
    query_window.title("Live Query")
    
    tk.Label(query_window, text="Masukkan Query").grid(row=0, column=0, padx=10, pady=5)
    entry_query = tk.Entry(query_window, width=60)
    entry_query.grid(row=0, column=1, padx=10, pady=5)
    
    btn_execute = tk.Button(query_window, text="Jalankan", command=execute_query)
    btn_execute.grid(row=1, column=0, columnspan=2, pady=10)

# Menu Utama
root = tk.Tk()
root.title("Menu Utama Database")
root.geometry("400x300")

btn_input = tk.Button(root, text="Input Data Baru", command=input_data, width=30)
btn_input.pack(pady=10)

btn_delete = tk.Button(root, text="Hapus Data", command=delete_data, width=30)
btn_delete.pack(pady=10)

btn_update = tk.Button(root, text="Update Data", command=update_data, width=30)
btn_update.pack(pady=10)

btn_live_query = tk.Button(root, text="Live Query", command=live_query, width=30)
btn_live_query.pack(pady=10)

root.mainloop()
