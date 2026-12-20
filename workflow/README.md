# Mesin Workflow

`engine.py` menegakkan status Waiting/Working/Review/Revision/Approved/Completed,
dependensi, bukti wajib, alasan revisi, larangan self-approval, dan gerbang
persetujuan pemilik. Diadaptasi dari mesin workflow AI MAKER yang teruji 7/7
pada 21 Desember 2026; pengujian repo ini ada di `tests/test_workflow.py`.
