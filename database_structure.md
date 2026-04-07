# Hotel Broker Application – Database Structure (Final)

## 1. User (Django built-in)
- id (PK)
- username, password, email, etc.
- Group: “Sales” or “Reservation Staff” (set by superadmin via Django admin)

## 2. Client
- id (PK)
- name
- contact_info
- address
- created_at

## 3. Hotel
- id (PK)
- name
- city (Makkah/Madinah)
- star_rating
- area
- distance_to_mosque
- created_at

## 4. RoomType
- id (PK)
- hotel (FK to Hotel)
- name (e.g., Standard, Deluxe)
- capacity
- created_at

## 5. Reservation
- id (PK)
- client (FK to Client)
- hotel (FK to Hotel)
- creator (FK to User, sales/staff yang membuat reservasi)
- check_in
- check_out
- total_amount_sar (total tagihan dalam SAR, hasil kalkulasi dari detail reservasi)
- status (choices: draft/inquiry, confirmed, not_available, rejected)
- confirmation_letter (file, **wajib di-upload saat status confirmed dan setiap revisi/edit reservasi**)
- status_note (opsional, alasan jika not_available/rejected)
- created_at

## 6. ReservationDetail
- id (PK)
- reservation (FK ke Reservation)
- room_type (FK ke RoomType)
- rooms (jumlah kamar)
- price_per_room (in SAR, rate dari HO dan harga jual ke klien, boleh 0/null saat draft)
- total_price (in SAR, rooms x price_per_room)

## 7. Payment
- id (PK)
- reservation (FK ke Reservation, hanya untuk status confirmed)
- amount (nominal pembayaran sesuai currency)
- currency (misal: 'SAR', 'IDR', 'USD')
- exchange_rate (kurs ke SAR, nullable jika currency='SAR')
- amount_in_sar (nominal pembayaran dalam SAR, hasil konversi)
- payment_date
- payment_method
- staff (FK ke User, staff yang memproses pembayaran)
- note

---

### Catatan
- Inquiry/draft bisa dibuat oleh sales/staff, hanya pembuat yang bisa edit sebelum confirmed.
- Semua staff bisa mengelola reservasi yang sudah confirmed.
- Payment hanya untuk reservation berstatus confirmed.
- confirmation_letter wajib di-upload saat status confirmed dan setiap revisi/edit.
- price_per_room boleh 0/null saat draft, wajib diisi saat confirmed.

---

### User Interface & Role Access (Final)

#### Sales
- Dashboard hanya menampilkan:
  - Fitur pencarian client
  - Ringkasan kebiasaan pembelian client
  - Rekomendasi hotel untuk client
  - Menu reservasi (buat, edit, kelola reservasi milik sendiri)
- Tidak dapat mengakses data manajemen hotel, client, pembayaran, atau reservasi milik user lain.

#### Staff (Reservation Management)
- Dashboard manajemen:
  - Melihat dan mengelola semua reservasi berstatus confirmed
  - Validasi, revisi, dan update data reservasi confirmed
  - Proses dan monitoring pembayaran (multi-currency)
  - Manajemen data hotel, client, room type (opsional)
  - Monitoring outstanding pembayaran dan pelaporan

---
