"""Google Flow / Veo — panduan + prompt package, BUKAN klien API.

Fakta terverifikasi (21 Des 2026): render nyata berhasil melalui browser
dengan akun pemilik, Veo 3.1 Lite, vertikal 9:16 720x1280, 8 detik,
10 kredit/shot, kredit gratis harian terbatas. Tidak ada API publik yang
dipakai proyek ini, jadi modul ini tidak mengarang endpoint: ia menyiapkan
prompt package copy-ready dan mencatat hasil render/kredit apa adanya.
"""
from __future__ import annotations
from dataclasses import dataclass, field

VERIFIED_COST_CREDITS_PER_SHOT = 10
VERIFIED_MODEL = "Veo 3.1 Lite"
VERIFIED_FORMAT = "vertical 9:16, 720x1280, 8 seconds, 1 output"

@dataclass
class FlowShotPackage:
    shot: int
    prompt: str
    status: str = "Waiting"          # Waiting/Rendered/Failed — diisi dari hasil nyata
    credits_used: int = 0
    output_file: str = ""
    failure_message: str = ""

@dataclass
class FlowRenderPlan:
    project: str
    shots: list[FlowShotPackage] = field(default_factory=list)

    @property
    def estimated_credits(self) -> int:
        return len(self.shots) * VERIFIED_COST_CREDITS_PER_SHOT

    def record_result(self, shot: int, *, ok: bool, output_file: str = "",
                      failure_message: str = "", credits_used: int = 0) -> None:
        """Catat hasil render AKTUAL dari Flow; jangan panggil sebelum render terjadi."""
        pkg = next(s for s in self.shots if s.shot == shot)
        pkg.status = "Rendered" if ok else "Failed"
        pkg.output_file = output_file
        pkg.failure_message = failure_message
        pkg.credits_used = credits_used

INSTRUCTIONS = """
1. Minta persetujuan pemilik untuk jumlah shot/kredit sebelum render.
2. Login Flow dengan akun pemilik (18+), buat proyek, pilih Veo termurah,
   vertikal 9:16, 8 detik, 1 output. Periksa biaya tampil per shot;
   berhenti bila melebihi persetujuan atau paywall muncul.
3. Tempel prompt per shot, unduh MP4 hasil, verifikasi ffprobe.
4. Catat hasil dan kredit aktual dengan record_result(); shot gagal tidak
   diulang tanpa persetujuan baru.
"""
