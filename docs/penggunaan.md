# Penggunaan

Boss AI menerima perintah pemilik, membuat pekerjaan di mesin workflow
(`workflow/engine.py`), menugaskan karyawan (skill), memantau status
Waiting/Working/Review/Revision/Approved/Completed, meminta revisi beralasan,
menyetujui hasil berbukti, dan melaporkan ke pemilik.

Render memakai kredit dan publikasi selalu menunggu persetujuan eksplisit pemilik.
Contoh kode lengkap ada di README dan `examples/ceo-dingin/`.
