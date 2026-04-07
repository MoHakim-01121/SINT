# Gambaran Besar Prototype Aplikasi Broker Hotel

## 1. Tujuan Utama
Aplikasi ini menjadi alat bantu tim sales saat bertemu client (travel agent umrah), agar penawaran hotel lebih tepat sasaran, cepat, dan sesuai preferensi client berdasarkan data historis.

---

## 2. Fitur Utama
- **Sales:**
  - Login satu pintu untuk semua user.
  - Pencarian dan pemilihan client (autocomplete/search bar).
  - Setelah memilih client, dashboard sales menampilkan:
    1. **Ringkasan kebiasaan pembelian client:**
       - Hotel yang paling sering dipesan
       - Kategori bintang hotel favorit (3, 4, 5)
       - Area hotel favorit (Makkah/Madinah, Ajyad, dsb)
       - Rata-rata jarak hotel ke Masjid
       - Kisaran harga yang biasa dibeli
    2. **Rekomendasi hotel:**
       - Daftar hotel yang fiturnya paling sesuai dengan kebiasaan client (content-based recommendation)
       - Tabel/kartu: nama hotel, bintang, area, jarak ke Masjid, harga, kota
  - Menu reservasi (buat, edit, kelola reservasi milik sendiri)
  - Mengubah status reservasi ke confirmed (wajib upload confirmation letter), not_available, atau rejected.
- **Staff:**
  - Dashboard manajemen reservasi: melihat dan mengelola semua reservasi berstatus confirmed.
  - Validasi, revisi, dan update data reservasi confirmed.
  - Proses dan monitoring pembayaran (multi-currency).
  - Manajemen data hotel, client, room type (opsional).
  - Monitoring outstanding pembayaran dan pelaporan.

---

## 3. Alur Kerja Pengguna
1. Sales login → cari/pilih client.
2. Dashboard sales tampilkan:
   - Ringkasan kebiasaan pembelian client.
   - Daftar rekomendasi hotel.
   - Menu reservasi (buat, edit, kelola reservasi milik sendiri).
3. Sales menawarkan hotel ke client, lalu membuat reservasi inquiry/draft.
4. Jika deal, sales upload confirmation letter dan ubah status ke confirmed.
5. Staff mengelola reservasi confirmed dan pembayaran.
6. Outstanding pembayaran otomatis terpantau.

---

## 4. Manfaat Prototype
- Penawaran hotel lebih personal dan data-driven.
- Proses negosiasi lebih cepat, peluang closing meningkat.
- Semua proses terdokumentasi dan mudah diaudit.
- Role-based access: sales dan staff hanya melihat dan mengelola fitur sesuai tugasnya.

---

*Dokumen ini merangkum gambaran besar sistem, fitur utama, dan alur kerja prototype aplikasi broker hotel berbasis Django, dengan penekanan pada fitur analisis kebiasaan client dan rekomendasi hotel untuk mendukung proses penjualan yang lebih efektif.*
