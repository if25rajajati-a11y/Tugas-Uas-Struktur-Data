
import csv, os

FILE = "data_tiket_pesawat.csv"
HEADER = ["id", "nama", "email", "asal", "tujuan", "tanggal", "kelas"]
KELAS_VALID = {"ekonomi": "Ekonomi", "bisnis": "Bisnis", "first": "First Class"}


# ================= LINKED LIST =================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def tambah(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node

    def cari(self, id_tiket):  # Linear Search
        cur = self.head
        while cur:
            if cur.data["id"] == id_tiket:
                return cur
            cur = cur.next
        return None

    def hapus(self, id_tiket):
        cur = self.head
        prev = None

        while cur:
            if cur.data["id"] == id_tiket:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                return True
            prev = cur
            cur = cur.next

        return False

    def to_list(self):
        hasil = []
        cur = self.head
        while cur:
            hasil.append(cur.data)
            cur = cur.next
        return hasil

    def from_list(self, data):
        self.head = None
        for d in data:
            self.tambah(d)


# ================= QUEUE CHECK-IN =================
class Queue:
    def __init__(self):
        self.data = []

    def enqueue(self, penumpang):
        self.data.append(penumpang)

    def dequeue(self):
        if self.data:
            return self.data.pop(0)
        return None

    def tampil(self):
        return self.data

    def kosong(self):
        return len(self.data) == 0


# ================= CSV =================
def load_csv(ll):
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=HEADER).writeheader()
        return

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ll.tambah(row)


def save_csv(ll):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(ll.to_list())


# ================= FITUR BANTU =================
def input_wajib(teks):
    while True:
        isi = input(teks).strip()
        if isi:
            return isi
        print("Input tidak boleh kosong!")


def pilih_kelas(default=None):
    while True:
        teks = "Kelas (Ekonomi/Bisnis/First): "
        if default:
            teks = f"Kelas [{default}] kosongkan jika tetap: "

        isi = input(teks).strip().lower()

        if default and isi == "":
            return default

        if isi in KELAS_VALID:
            return KELAS_VALID[isi]

        print("Kelas tidak valid!")


def generate_id(ll):
    nomor = 0
    for d in ll.to_list():
        if d["id"].startswith("T") and d["id"][1:].isdigit():
            nomor = max(nomor, int(d["id"][1:]))
    return f"T{nomor + 1:03d}"


def tampilkan(data):
    if not data:
        print("\nData kosong.")
        return

    print("\nID    Nama          Asal       Tujuan     Tanggal       Kelas")
    print("-" * 65)
    for d in data:
        print(f"{d['id']:<5} {d['nama']:<13} {d['asal']:<10} {d['tujuan']:<10} {d['tanggal']:<13} {d['kelas']}")
    print("-" * 65)


def bubble_sort(data):  # Bubble Sort berdasarkan nama
    data = data.copy()
    n = len(data)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j]["nama"].lower() > data[j + 1]["nama"].lower():
                data[j], data[j + 1] = data[j + 1], data[j]

    return data


# ================= MENU UTAMA =================
def main():
    ll = LinkedList()
    antrean = Queue()
    load_csv(ll)

    while True:
        print("\n======================================")
        print(" SISTEM PEMESANAN TIKET PESAWAT")
        print("======================================")
        print("1. Tambah Pemesanan")
        print("2. Lihat Semua Pemesanan")
        print("3. Cari Pemesanan")
        print("4. Update Pemesanan")
        print("5. Hapus Pemesanan")
        print("6. Urutkan Nama Penumpang")
        print("7. Antrean Check-in")
        print("8. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            data = {
                "id": generate_id(ll),
                "nama": input_wajib("Nama     : "),
                "email": input_wajib("Email    : "),
                "asal": input_wajib("Asal     : "),
                "tujuan": input_wajib("Tujuan   : "),
                "tanggal": input_wajib("Tanggal  : "),
                "kelas": pilih_kelas()
            }
            ll.tambah(data)
            save_csv(ll)
            print(f"Pemesanan berhasil! ID: {data['id']}")

        elif pilih == "2":
            tampilkan(ll.to_list())

        elif pilih == "3":
            id_cari = input_wajib("Masukkan ID: ")
            hasil = ll.cari(id_cari)

            if hasil:
                tampilkan([hasil.data])
            else:
                print("Data tidak ditemukan.")

        elif pilih == "4":
            id_update = input_wajib("Masukkan ID yang diupdate: ")
            node = ll.cari(id_update)

            if node:
                print("Kosongkan jika tidak ingin diubah.")
                nama = input(f"Nama [{node.data['nama']}]: ").strip()
                email = input(f"Email [{node.data['email']}]: ").strip()
                asal = input(f"Asal [{node.data['asal']}]: ").strip()
                tujuan = input(f"Tujuan [{node.data['tujuan']}]: ").strip()
                tanggal = input(f"Tanggal [{node.data['tanggal']}]: ").strip()
                kelas = pilih_kelas(node.data["kelas"])

                if nama:
                    node.data["nama"] = nama
                if email:
                    node.data["email"] = email
                if asal:
                    node.data["asal"] = asal
                if tujuan:
                    node.data["tujuan"] = tujuan
                if tanggal:
                    node.data["tanggal"] = tanggal

                node.data["kelas"] = kelas
                save_csv(ll)
                print("Data berhasil diupdate.")
            else:
                print("Data tidak ditemukan.")

        elif pilih == "5":
            id_hapus = input_wajib("Masukkan ID yang dihapus: ")
            if ll.hapus(id_hapus):
                save_csv(ll)
                print("Data berhasil dihapus.")
            else:
                print("Data tidak ditemukan.")

        elif pilih == "6":
            data_urut = bubble_sort(ll.to_list())
            tampilkan(data_urut)

            simpan = input("Simpan hasil urutan? (y/n): ").lower()
            if simpan == "y":
                ll.from_list(data_urut)
                save_csv(ll)
                print("Data berhasil diurutkan dan disimpan.")

        elif pilih == "7":
            print("\n1. Tambah ke antrean")
            print("2. Proses check-in")
            print("3. Lihat antrean")
            sub = input("Pilih: ")

            if sub == "1":
                id_tiket = input_wajib("Masukkan ID tiket: ")
                node = ll.cari(id_tiket)

                if node:
                    antrean.enqueue(node.data)
                    print(f"{node.data['nama']} masuk antrean check-in.")
                else:
                    print("ID tidak ditemukan.")

            elif sub == "2":
                penumpang = antrean.dequeue()

                if penumpang:
                    print(f"Check-in berhasil: {penumpang['nama']} - {penumpang['tujuan']}")
                else:
                    print("Antrean kosong.")

            elif sub == "3":
                tampilkan(antrean.tampil())

        elif pilih == "8":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
