import tkinter as tk
from tkinter import ttk, messagebox

# ==================================
# LIBRARY MANAGEMENT SYSTEM
# Kelompok26 Shift04
# ==================================

# Materi 1: Variabel dan Tipe Data
daftar_buku = []


# Materi 2: Function dan Input/Output
def tambah_buku():
    judul = entry_judul.get()
    penulis = entry_penulis.get()
    stok = entry_stok.get()

    if judul == "" or penulis == "" or stok == "":
        messagebox.showwarning("Peringatan", "Semua data harus diisi!")
        return

    # Materi 3: Percabangan
    if not stok.isdigit() or int(stok) <= 0:
        messagebox.showwarning("Peringatan", "Stok harus berupa angka positif!")
        return

    buku = {
        "judul": judul,
        "penulis": penulis,
        "stok": int(stok)
    }

    daftar_buku.append(buku)

    tampilkan_buku()
    bersihkan_input()

    messagebox.showinfo("Berhasil", "Buku berhasil ditambahkan!")


def tampilkan_buku():
    # Menghapus isi tabel sebelumnya
    for item in tabel.get_children():
        tabel.delete(item)

    # Materi 4: Perulangan
    for nomor, buku in enumerate(daftar_buku, start=1):
        tabel.insert(
            "",
            "end",
            values=(
                nomor,
                buku["judul"],
                buku["penulis"],
                buku["stok"]
            )
        )

    label_total.config(text=f"Total Judul Buku: {len(daftar_buku)}")


def hapus_buku():
    pilihan = tabel.selection()

    if not pilihan:
        messagebox.showwarning("Peringatan", "Pilih buku yang ingin dihapus!")
        return

    nomor = tabel.item(pilihan[0], "values")[0]
    indeks = int(nomor) - 1

    del daftar_buku[indeks]

    tampilkan_buku()

    messagebox.showinfo("Berhasil", "Buku berhasil dihapus!")


def cari_buku():
    kata_kunci = entry_cari.get().lower()

    if kata_kunci == "":
        tampilkan_buku()
        return

    for item in tabel.get_children():
        tabel.delete(item)

    ditemukan = False

    for nomor, buku in enumerate(daftar_buku, start=1):
        if kata_kunci in buku["judul"].lower():
            tabel.insert(
                "",
                "end",
                values=(
                    nomor,
                    buku["judul"],
                    buku["penulis"],
                    buku["stok"]
                )
            )
            ditemukan = True

    if not ditemukan:
        messagebox.showinfo("Hasil Pencarian", "Buku tidak ditemukan!")


def bersihkan_input():
    entry_judul.delete(0, tk.END)
    entry_penulis.delete(0, tk.END)
    entry_stok.delete(0, tk.END)


# ==================================
# MEMBUAT GUI
# ==================================

root = tk.Tk()
root.title("Library Management System")
root.geometry("850x600")
root.configure(bg="#F1F5F9")
root.resizable(False, False)

# Header
header = tk.Frame(root, bg="#1E3A5F", height=100)
header.pack(fill="x")

tk.Label(
    header,
    text="LIBRARY MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#1E3A5F"
).pack(pady=(18, 5))

tk.Label(
    header,
    text="Kelompok26 Shift04",
    font=("Arial", 10),
    fg="#CBD5E1",
    bg="#1E3A5F"
).pack()

# Container utama
main = tk.Frame(root, bg="#F1F5F9", padx=25, pady=20)
main.pack(fill="both", expand=True)

# Form input
tk.Label(
    main,
    text="Tambah Data Buku",
    font=("Arial", 15, "bold"),
    bg="#F1F5F9",
    fg="#1E293B"
).pack(anchor="w", pady=(0, 10))

form = tk.Frame(main, bg="white", padx=15, pady=15)
form.pack(fill="x")

tk.Label(form, text="Judul Buku", bg="white").grid(
    row=0, column=0, sticky="w", padx=5, pady=5
)

entry_judul = tk.Entry(form, width=25, font=("Arial", 10))
entry_judul.grid(row=0, column=1, padx=5, pady=5)

tk.Label(form, text="Nama Penulis", bg="white").grid(
    row=0, column=2, sticky="w", padx=5, pady=5
)

entry_penulis = tk.Entry(form, width=25, font=("Arial", 10))
entry_penulis.grid(row=0, column=3, padx=5, pady=5)

tk.Label(form, text="Jumlah Stok", bg="white").grid(
    row=1, column=0, sticky="w", padx=5, pady=10
)

entry_stok = tk.Entry(form, width=25, font=("Arial", 10))
entry_stok.grid(row=1, column=1, padx=5, pady=10)

btn_tambah = tk.Button(
    form,
    text="+ Tambah Buku",
    bg="#2563EB",
    fg="white",
    font=("Arial", 10, "bold"),
    width=20,
    command=tambah_buku
)
btn_tambah.grid(row=1, column=2, columnspan=2, padx=5, pady=10)

# Bagian pencarian
search_frame = tk.Frame(main, bg="#F1F5F9")
search_frame.pack(fill="x", pady=15)

tk.Label(
    search_frame,
    text="Daftar Buku",
    font=("Arial", 15, "bold"),
    bg="#F1F5F9"
).pack(side="left")

entry_cari = tk.Entry(search_frame, width=25, font=("Arial", 10))
entry_cari.pack(side="right", padx=5)

tk.Button(
    search_frame,
    text="Cari",
    bg="#0F766E",
    fg="white",
    width=10,
    command=cari_buku
).pack(side="right")

# Tabel buku
table_frame = tk.Frame(main, bg="white")
table_frame.pack(fill="both", expand=True)

kolom = ("No", "Judul Buku", "Nama Penulis", "Stok")

tabel = ttk.Treeview(
    table_frame,
    columns=kolom,
    show="headings",
    height=10
)

tabel.heading("No", text="No")
tabel.heading("Judul Buku", text="Judul Buku")
tabel.heading("Nama Penulis", text="Nama Penulis")
tabel.heading("Stok", text="Stok")

tabel.column("No", width=50, anchor="center")
tabel.column("Judul Buku", width=300)
tabel.column("Nama Penulis", width=300)
tabel.column("Stok", width=100, anchor="center")

tabel.pack(fill="both", expand=True, padx=5, pady=5)

# Tombol hapus dan total
bottom = tk.Frame(main, bg="#F1F5F9")
bottom.pack(fill="x", pady=12)

tk.Button(
    bottom,
    text="Hapus Buku",
    bg="#DC2626",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    command=hapus_buku
).pack(side="left")

label_total = tk.Label(
    bottom,
    text="Total Judul Buku: 0",
    font=("Arial", 11, "bold"),
    bg="#F1F5F9",
    fg="#1E3A5F"
)
label_total.pack(side="right")

# Menjalankan aplikasi
root.mainloop()