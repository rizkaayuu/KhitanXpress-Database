import psycopg2
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from tkinter import Tk, Frame, Button, PhotoImage
from tkinter import Tk, Frame, Label
from PIL import Image, ImageTk

# Koneksi ke Database PostgreSQL
def connect_db():
    try:
        conn = psycopg2.connect(
            dbname="khitanxpress",  # Ganti dengan nama database Anda
            user="postgres",         # Ganti dengan username PostgreSQL Anda
            password="9phjdji8",     # Ganti dengan password PostgreSQL Anda
            host="localhost",       # Ganti jika PostgreSQL berjalan di host lain
            port="5432"             # Default port PostgreSQL
        )
        return conn
    except Exception as e:
        messagebox.showerror("Koneksi Error", f"Tidak bisa konek ke database!\n{e}")
        return None
        
class Application:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi dengan Halaman Home, Input, Query, Update, dan Remove")
        self.root.geometry("1920x1080")  # Set ukuran layar

        # Membuat Frame untuk setiap halaman
        self.frame_home = tk.Frame(self.root)
        self.frame_input = tk.Frame(self.root)
        self.frame_update = tk.Frame(self.root)
        self.frame_remove = tk.Frame(self.root)
        self.frame_query = tk.Frame(self.root)

        # Langsung memanggil show_home() untuk memastikan Home muncul pertama kali
        self.show_home()

    def show_home(self):
        # Menyembunyikan semua frame lainnya
        for frame in (self.frame_input, self.frame_update, self.frame_remove, self.frame_query):
            frame.pack_forget()

        # Menampilkan frame home
        self.frame_home.pack(fill="both", expand=True)

        # Mengatur gambar latar belakang untuk halaman Home
        img = Image.open("1.png")  # Gambar untuk halaman Home
        img = img.resize((self.root.winfo_width(), self.root.winfo_height()), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)

        label = tk.Label(self.frame_home, image=img_tk)
        label.image = img_tk  # Menyimpan referensi gambar untuk menghindari garbage collection
        label.place(x=0, y=0, relwidth=1, relheight=1)
        
        # Tombol "Home"
        img_home = Image.open("home_putih.png").resize((136, 44), Image.Resampling.LANCZOS)
        self.image_home = ImageTk.PhotoImage(img_home)  # Referensi gambar tombol Home
        self.home_button = Button(self.frame_home, image=self.image_home, command=self.show_home, borderwidth=0)
        self.home_button.place(x=621, y=13)

        # Tombol "Input Data"
        img_input = Image.open("input_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_input = ImageTk.PhotoImage(img_input)  # Referensi gambar tombol Input Data
        self.input_button = Button(self.frame_home, image=self.image_input, command=self.show_input, borderwidth=0)
        self.input_button.place(x=770, y=13)

        # Tombol "Update Data"
        img_update = Image.open("update_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_update = ImageTk.PhotoImage(img_update)  # Referensi gambar tombol Update Data
        self.update_button = Button(self.frame_home, image=self.image_update, command=self.show_update, borderwidth=0)
        self.update_button.place(x=919, y=13)

        # Tombol "Remove Data"
        img_remove = Image.open("remove_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_remove = ImageTk.PhotoImage(img_remove)  # Referensi gambar tombol Remove Data
        self.remove_button = Button(self.frame_home, image=self.image_remove, command=self.show_remove, borderwidth=0)
        self.remove_button.place(x=1068, y=13)

        # Tombol "Live Query"
        img_query = Image.open("live_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_query = ImageTk.PhotoImage(img_query)  # Referensi gambar tombol Live Query
        self.query_button = Button(self.frame_home, image=self.image_query, command=self.show_query, borderwidth=0)
        self.query_button.place(x=1217, y=13)

    def show_input(self):
        self.clear_frames()
        self.frame_input.pack(fill="both", expand=True)

        img = Image.open("2.png")  # Gambar untuk halaman Input
        img = img.resize((self.root.winfo_width(), self.root.winfo_height()), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)

        label = tk.Label(self.frame_input, image=img_tk)
        label.image = img_tk
        label.place(x=0, y=0, relwidth=1, relheight=1)

        # tk.Label(self.frame_input, text="ID Pasien").place(x=100, y=100)
        entry_id_pasien = tk.Entry(self.frame_input, width=68, font=("Arial", 14))
        entry_id_pasien.place(x=390, y=255)

        # tk.Label(self.frame_input, text="Nama Pasien").place(x=100, y=140)
        entry_nama = tk.Entry(self.frame_input, width=68, font=("Arial", 14))
        entry_nama.place(x=390, y=321)

        # tk.Label(self.frame_input, text="Tanggal Lahir (YYYY-MM-DD)").place(x=100, y=180)
        entry_tanggal_lahir = tk.Entry(self.frame_input, width=68, font=("Arial", 14))
        entry_tanggal_lahir.place(x=390, y=391)

        # tk.Label(self.frame_input, text="No Telepon").place(x=100, y=220)
        entry_no_telepon = tk.Entry(self.frame_input, width=68, font=("Arial", 14))
        entry_no_telepon.place(x=390, y=462)

        # tk.Label(self.frame_input, text="Alamat").place(x=100, y=260)
        entry_alamat = tk.Entry(self.frame_input, width=68, font=("Arial", 14))
        entry_alamat.place(x=390, y=532)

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
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menambahkan data:\n{e}")

        # tk.Button(self.frame_input, text="Submit", command=save_data, width=20, height=2).place(x=150, y=620)
        # # tk.Button(self.frame_input, text="Kembali", command=self.show_home).place(x=180, y=300)
        # # Tombol "Home"
        img_submit = Image.open("submit.png").resize((236, 55), Image.Resampling.LANCZOS)
        self.image_submit = ImageTk.PhotoImage(img_submit)  # Referensi gambar tombol Submit
        self.submit_button = Button(self.frame_input, image=self.image_submit, command=save_data, borderwidth=0)
        self.submit_button.place(x=1005, y=609)  # Adjust position as needed

    # Tombol "Home"
        img_home = Image.open("home_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_home = ImageTk.PhotoImage(img_home)  # Referensi gambar tombol Home
        self.home_button = Button(self.frame_input, image=self.image_home, command=self.show_home, borderwidth=0)
        self.home_button.place(x=621, y=13)

        # Tombol "Input Data"
        img_input = Image.open("input_putih.png").resize((136, 44), Image.Resampling.LANCZOS)
        self.image_input = ImageTk.PhotoImage(img_input)  # Referensi gambar tombol Input Data
        self.input_button = Button(self.frame_input, image=self.image_input, command=self.show_input, borderwidth=0)
        self.input_button.place(x=769, y=12)

        # Tombol "Update Data"
        img_update = Image.open("update_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_update = ImageTk.PhotoImage(img_update)  # Referensi gambar tombol Update Data
        self.update_button = Button(self.frame_input, image=self.image_update, command=self.show_update, borderwidth=0)
        self.update_button.place(x=919, y=13)

        # Tombol "Remove Data"
        img_remove = Image.open("remove_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_remove = ImageTk.PhotoImage(img_remove)  # Referensi gambar tombol Remove Data
        self.remove_button = Button(self.frame_input, image=self.image_remove, command=self.show_remove, borderwidth=0)
        self.remove_button.place(x=1068, y=13)

        # Tombol "Live Query"
        img_query = Image.open("live_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_query = ImageTk.PhotoImage(img_query)  # Referensi gambar tombol Live Query
        self.query_button = Button(self.frame_input, image=self.image_query, command=self.show_query, borderwidth=0)
        self.query_button.place(x=1217, y=13)


    def show_update(self):
        self.clear_frames()
        self.frame_update.pack(fill="both", expand=True)

        img = Image.open("3.png")  # Gambar untuk halaman Update
        img = img.resize((self.root.winfo_width(), self.root.winfo_height()), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)

        label = tk.Label(self.frame_update, image=img_tk)
        label.image = img_tk
        label.place(x=0, y=0, relwidth=1, relheight=1)

        # tk.Label(self.frame_update, text="ID Pasien").place(x=100, y=100)
        entry_id = tk.Entry(self.frame_update, width=68, font=("Arial", 14))
        entry_id.place(x=390, y=255)

        # tk.Label(self.frame_update, text="Nama Baru").place(x=100, y=140)
        entry_nama = tk.Entry(self.frame_update, width=68, font=("Arial", 14))
        entry_nama.place(x=390, y=321)

        # tk.Label(self.frame_update, text="Tanggal Lahir Baru (YYYY-MM-DD)").place(x=100, y=180)
        entry_tanggal_lahir = tk.Entry(self.frame_update, width=68, font=("Arial", 14))
        entry_tanggal_lahir.place(x=390, y=391)

        # tk.Label(self.frame_update, text="No Telepon Baru").place(x=100, y=220)
        entry_no_telepon = tk.Entry(self.frame_update, width=68, font=("Arial", 14))
        entry_no_telepon.place(x=390, y=462)

        # tk.Label(self.frame_update, text="Alamat Baru").place(x=100, y=260)
        entry_alamat = tk.Entry(self.frame_update, width=68, font=("Arial", 14))
        entry_alamat.place(x=390, y=532)

        def update_data():
            id_pasien = entry_id.get()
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
                cur.execute("UPDATE pasien SET nama_pasien = %s, tanggal_lahir = %s, no_telepon = %s, alamat = %s WHERE id_pasien = %s",
                            (nama, tanggal_lahir, no_telepon, alamat, id_pasien))
                conn.commit()
                cur.close()
                conn.close()
                messagebox.showinfo("Sukses", "Data berhasil diperbarui!")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal memperbarui data:\n{e}")

        tk.Button(self.frame_update, text="Update", command=update_data, width=20, height=2).place(x=150, y=620)

        img_home = Image.open("home_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_home = ImageTk.PhotoImage(img_home)  # Referensi gambar tombol Home
        self.home_button = Button(self.frame_update, image=self.image_home, command=self.show_home, borderwidth=0)
        self.home_button.place(x=621, y=13)

        # Tombol "Input Data"
        img_input = Image.open("input_hitam.png").resize((138, 43), Image.Resampling.LANCZOS)
        self.image_input = ImageTk.PhotoImage(img_input)  # Referensi gambar tombol Input Data
        self.input_button = Button(self.frame_update, image=self.image_input, command=self.show_input, borderwidth=0)
        self.input_button.place(x=769, y=13)

        # Tombol "Update Data"
        img_update = Image.open("update_putih.png").resize((136, 44), Image.Resampling.LANCZOS)
        self.image_update = ImageTk.PhotoImage(img_update)  # Referensi gambar tombol Update Data
        self.update_button = Button(self.frame_update, image=self.image_update, command=self.show_update, borderwidth=0)
        self.update_button.place(x=917, y=12)

        # Tombol "Remove Data"
        img_remove = Image.open("remove_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_remove = ImageTk.PhotoImage(img_remove)  # Referensi gambar tombol Remove Data
        self.remove_button = Button(self.frame_update, image=self.image_remove, command=self.show_remove, borderwidth=0)
        self.remove_button.place(x=1068, y=13)

        # Tombol "Live Query"
        img_query = Image.open("live_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_query = ImageTk.PhotoImage(img_query)  # Referensi gambar tombol Live Query
        self.query_button = Button(self.frame_update, image=self.image_query, command=self.show_query, borderwidth=0)
        self.query_button.place(x=1217, y=13)
        

    def show_remove(self):
        self.clear_frames()
        self.frame_remove.pack(fill="both", expand=True)

        img = Image.open("hapus.jpg")  
        img = img.resize((self.root.winfo_width(), self.root.winfo_height()), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)

        label = tk.Label(self.frame_remove, image=img_tk)
        label.image = img_tk
        label.place(x=0, y=0, relwidth=1, relheight=1)

        # tk.Label(self.frame_remove, text="ID Pasien").place(x=100, y=100)
        entry_id = tk.Entry(self.frame_remove, width=68, font=("Arial", 14))
        entry_id.place(x=390, y=254)

        def remove_data():
            id_pasien = entry_id.get()

            if not id_pasien:
                messagebox.showwarning("Input Error", "ID Pasien harus diisi!")
                return

            try:
                conn = connect_db()
                if not conn:
                    return
                cur = conn.cursor()
                cur.execute("DELETE FROM pasien WHERE id_pasien = %s", (id_pasien,))
                conn.commit()
                cur.close()
                conn.close()
                messagebox.showinfo("Sukses", "Data berhasil dihapus!")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menghapus data:\n{e}")

        tk.Button(self.frame_remove, text="Submit", command=remove_data, width=20, height=2).place(x=150, y=620)
        # tk.Button(self.frame_remove, text="Kembali", command=self.show_home).place(x=180, y=300)

        img_home = Image.open("home_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_home = ImageTk.PhotoImage(img_home)  # Referensi gambar tombol Home
        self.home_button = Button(self.frame_remove, image=self.image_home, command=self.show_home, borderwidth=0)
        self.home_button.place(x=621, y=13)

        # Tombol "Input Data"
        img_input = Image.open("input_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_input = ImageTk.PhotoImage(img_input)  # Referensi gambar tombol Input Data
        self.input_button = Button(self.frame_remove, image=self.image_input, command=self.show_input, borderwidth=0)
        self.input_button.place(x=769, y=13)

        # Tombol "Update Data"
        img_update = Image.open("update_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_update = ImageTk.PhotoImage(img_update)  # Referensi gambar tombol Update Data
        self.update_button = Button(self.frame_remove, image=self.image_update, command=self.show_update, borderwidth=0)
        self.update_button.place(x=919, y=13)

        # Tombol "Remove Data"
        img_remove = Image.open("remove_putih.png").resize((137, 44), Image.Resampling.LANCZOS)
        self.image_remove = ImageTk.PhotoImage(img_remove)  # Referensi gambar tombol Remove Data
        self.remove_button = Button(self.frame_remove, image=self.image_remove, command=self.show_remove, borderwidth=0)
        self.remove_button.place(x=1066, y=12)

        # Tombol "Live Query"
        img_query = Image.open("live_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_query = ImageTk.PhotoImage(img_query)  # Referensi gambar tombol Live Query
        self.query_button = Button(self.frame_remove, image=self.image_query, command=self.show_query, borderwidth=0)
        self.query_button.place(x=1217, y=13)
        

    def show_query(self):
        self.clear_frames()
        self.frame_query.pack(fill="both", expand=True)

        img = Image.open("query.jpg")  # Gambar untuk halaman Query
        img = img.resize((self.root.winfo_width(), self.root.winfo_height()), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)

        label = tk.Label(self.frame_query, image=img_tk)
        label.image = img_tk
        label.place(x=0, y=0, relwidth=1, relheight=1)

        # tk.Label(self.frame_query, text="Masukkan Query SQL").place(x=100, y=100)
        self.query_entry = tk.Text(self.frame_query, height=3, width=140)
        self.query_entry.place(x=35, y=200)

        self.result_treeview = ttk.Treeview(self.frame_query, show="headings")
        self.result_treeview.place(x=35, y=260, width=1200, height=1000)

        img_home = Image.open("home_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_home = ImageTk.PhotoImage(img_home)  # Referensi gambar tombol Home
        self.home_button = Button(self.frame_query, image=self.image_home, command=self.show_home, borderwidth=0)
        self.home_button.place(x=621, y=13)

        # Tombol "Input Data"
        img_input = Image.open("input_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_input = ImageTk.PhotoImage(img_input)  # Referensi gambar tombol Input Data
        self.input_button = Button(self.frame_query, image=self.image_input, command=self.show_input, borderwidth=0)
        self.input_button.place(x=769, y=13)

        # Tombol "Update Data"
        img_update = Image.open("update_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_update = ImageTk.PhotoImage(img_update)  # Referensi gambar tombol Update Data
        self.update_button = Button(self.frame_query, image=self.image_update, command=self.show_update, borderwidth=0)
        self.update_button.place(x=919, y=13)

        # Tombol "Remove Data"
        img_remove = Image.open("remove_hitam.png").resize((138, 42), Image.Resampling.LANCZOS)
        self.image_remove = ImageTk.PhotoImage(img_remove)  # Referensi gambar tombol Remove Data
        self.remove_button = Button(self.frame_query, image=self.image_remove, command=self.show_remove, borderwidth=0)
        self.remove_button.place(x=1068, y=13)

        # Tombol "Live Query"
        img_query = Image.open("live_puih.png").resize((136, 44), Image.Resampling.LANCZOS)
        self.image_query = ImageTk.PhotoImage(img_query)  # Referensi gambar tombol Live Query
        self.query_button = Button(self.frame_query, image=self.image_query, command=self.show_query, borderwidth=0)
        self.query_button.place(x=1217, y=12)
        

        tk.Button(self.frame_query, text="Execute", command=self.execute_query, width=9, height=3).place(x=1164, y=197)
        # tk.Button(self.frame_query, text="Kembali", command=self.show_home).place(x=200, y=200)

    def execute_query(self):
        query = self.query_entry.get("1.0", tk.END).strip()
        if not query:
            messagebox.showwarning("Input Error", "Query tidak boleh kosong!")
            return

        try:
            conn = connect_db()
            if not conn:
                return
            cur = conn.cursor()
            cur.execute(query)

            # Jika query adalah SELECT, tampilkan hasilnya dalam tabel
            if query.strip().lower().startswith("select"):
                columns = [desc[0] for desc in cur.description]  # Mengambil nama kolom
                self.result_treeview["columns"] = columns  # Set kolom pada treeview

                # Set nama kolom pada heading
                for col in columns:
                    self.result_treeview.heading(col, text=col)
                    self.result_treeview.column(col, anchor="center")  # Menyelaraskan kolom ke tengah

                # Menghapus data sebelumnya jika ada
                for item in self.result_treeview.get_children():
                    self.result_treeview.delete(item)

                rows = cur.fetchall()  # Ambil semua data
                for row in rows:
                    self.result_treeview.insert("", "end", values=row)  # Menambahkan data ke dalam tabel
            else:
                conn.commit()  # Untuk query INSERT, UPDATE, DELETE, ALTER
                messagebox.showinfo("Sukses", f"Query berhasil dijalankan!\n{query}")

            cur.close()
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan saat menjalankan query:\n{e}")

    def clear_frames(self):
        for frame in [self.frame_home, self.frame_input, self.frame_update, self.frame_remove, self.frame_query]:
            frame.pack_forget()

root = tk.Tk()
app = Application(root)
app.show_home()
root.mainloop()
