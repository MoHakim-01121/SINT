# Planning & Breakdown Prototype Broker Hotel

## 1. Setup & Inisialisasi
- Inisialisasi project Django.
- Buat virtual environment & install dependencies (Django, Pillow, dsb).
- Buat apps: accounts, clients, hotels, reservations, payments, recommendations, (core/common jika perlu).

---

## 2. Database & Model
- Definisikan model di masing-masing app:
  - accounts: User (Django), group/role Sales & Staff
  - clients: Client
  - hotels: Hotel, RoomType
  - reservations: Reservation, ReservationDetail
  - payments: Payment
- Tambahkan relasi ForeignKey, FileField, validasi bisnis di model.
- Jalankan migrasi awal.

---

## 3. Authentication & Role Management
- Satu halaman login untuk semua user.
- Setup group/role Sales & Staff di Django admin.
- Middleware/logic redirect dashboard sesuai role:
  - Sales → dashboard sales
  - Staff → dashboard staff

---

## 4. CRUD Data Master (Staff/Admin)
- CRUD client (clients app)
- CRUD hotel & room type (hotels app)

---

## 5. Fitur Reservasi (Sales & Staff)
### a. Pencarian & Pemilihan Client
- Autocomplete/search client.
### b. Analisis Kebiasaan & Rekomendasi Hotel
- Panel kebiasaan pembelian client (statistik histori reservasi).
- Panel rekomendasi hotel (content-based).
### c. Reservasi
- Membuat reservasi (inquiry/draft), mengedit reservasi milik sendiri selama status draft.
- Mengubah status ke confirmed (wajib upload confirmation letter), not_available, atau rejected.
- Setelah status confirmed, semua staff bisa mengelola (validasi, revisi, pembayaran).

---

## 6. Fitur Staff (Tambahan)
- Dashboard manajemen reservasi confirmed.
- Proses pembayaran, monitoring outstanding, pelaporan.
- CRUD data hotel, client, room type (opsional).

---

## 7. Fitur Rekomendasi
- Modul analisis kebiasaan pembelian client (statistik histori reservasi).
- Modul rekomendasi hotel (content-based filtering).

---

## 8. Fitur Umum
- Upload & download confirmation letter.
- Validasi bisnis di backend (status, pembayaran, dsb).
- Notifikasi sederhana (opsional).

---

## 9. UI/UX
### a. Dashboard Sales
- Pencarian client, panel kebiasaan, rekomendasi hotel, menu reservasi (buat/edit/kelola milik sendiri).
### b. Dashboard Staff
- Manajemen reservasi confirmed, pembayaran, monitoring outstanding, CRUD data master.
- Navigasi dan notifikasi sederhana.
- Role-based access: sales dan staff hanya melihat dan mengelola fitur sesuai tugasnya.

---

## 10. Testing & Dokumentasi
- Unit test model & logic utama.
- Dokumentasi: README, database_structure.md, gambaran_besar_prototype.md.

---

**Urutan pengerjaan:**
1. Setup project & apps
2. Buat model & migrasi
3. Implementasi login & role
4. CRUD data master
5. Fitur reservasi & upload dokumen
6. Fitur analisis kebiasaan & rekomendasi
7. Fitur pembayaran & outstanding
8. UI/UX dashboard sales & staff
9. Testing & dokumentasi
