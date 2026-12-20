"""AI MAKER DRACIN STUDIO - mesin workflow produksi.

Mesin ini bukan simulasi dashboard: ia menegakkan transisi status,
dependensi antar-karyawan, bukti hasil, pemisahan reviewer, dan gerbang
persetujuan pemilik untuk pekerjaan yang memakai kredit/uang atau publikasi.
Dashboard nanti membaca/menulis state JSON yang sama melalui action resmi.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Iterable


class Status(str, Enum):
    WAITING = "Waiting"
    WORKING = "Working"
    REVIEW = "Review"
    REVISION = "Revision"
    APPROVED = "Approved"
    COMPLETED = "Completed"


ALLOWED: dict[Status, set[Status]] = {
    Status.WAITING: {Status.WORKING},
    Status.WORKING: {Status.WAITING, Status.REVIEW},
    Status.REVIEW: {Status.REVISION, Status.APPROVED},
    Status.REVISION: {Status.WORKING},
    Status.APPROVED: {Status.REVISION, Status.COMPLETED},
    Status.COMPLETED: set(),
}

APPROVER_ROLES = {"boss_ai", "ai_quality_control"}


class WorkflowError(ValueError):
    pass


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Task:
    id: str
    title: str
    owner: str
    status: Status = Status.WAITING
    depends_on: list[str] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    requires_owner_approval: bool = False
    owner_approved: bool = False
    history: list[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        data = asdict(self)
        data["status"] = self.status.value
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        data = dict(data)
        data["status"] = Status(data["status"])
        return cls(**data)


class StudioWorkflow:
    def __init__(self, tasks: Iterable[Task] = ()): 
        self.tasks: dict[str, Task] = {}
        for task in tasks:
            self.add(task)

    def add(self, task: Task) -> Task:
        if task.id in self.tasks:
            raise WorkflowError(f"task id duplikat: {task.id}")
        missing = [d for d in task.depends_on if d not in self.tasks]
        if missing:
            raise WorkflowError(f"dependensi belum ada: {', '.join(missing)}")
        self.tasks[task.id] = task
        return task

    def transition(
        self,
        task_id: str,
        target: Status | str,
        actor: str,
        *,
        evidence: Iterable[str] = (),
        note: str = "",
    ) -> Task:
        task = self.tasks[task_id]
        target = Status(target)
        if target not in ALLOWED[task.status]:
            raise WorkflowError(
                f"transisi tidak sah: {task.status.value} -> {target.value} ({task.id})"
            )

        new_evidence = [e.strip() for e in evidence if e and e.strip()]
        all_evidence = task.evidence + [e for e in new_evidence if e not in task.evidence]

        if target is Status.WORKING:
            unfinished = [
                d for d in task.depends_on
                if self.tasks[d].status is not Status.COMPLETED
            ]
            if unfinished:
                raise WorkflowError(
                    "dependensi belum Completed: " + ", ".join(unfinished)
                )
            if task.requires_owner_approval and not task.owner_approved:
                raise WorkflowError(
                    "butuh persetujuan pemilik sebelum Working "
                    "(kredit/uang, instalasi, atau publikasi)"
                )

        if target is Status.REVIEW and not all_evidence:
            raise WorkflowError("Review wajib membawa bukti hasil (file/laporan)")

        if target is Status.REVISION and not note.strip():
            raise WorkflowError("Revision wajib berisi alasan/catatan revisi")

        if target is Status.APPROVED:
            if actor not in APPROVER_ROLES:
                raise WorkflowError("hanya Boss AI atau AI QC yang boleh Approved")
            if actor == task.owner:
                raise WorkflowError("pemilik tugas tidak boleh menyetujui tugasnya sendiri")
            if not all_evidence:
                raise WorkflowError("Approved wajib berdasarkan bukti hasil")

        if target is Status.COMPLETED and not all_evidence:
            raise WorkflowError("Completed wajib memiliki bukti hasil")

        previous = task.status
        task.status = target
        task.evidence = all_evidence
        task.history.append(
            {
                "at": _now(),
                "actor": actor,
                "from": previous.value,
                "to": target.value,
                "note": note.strip(),
                "evidence": new_evidence,
            }
        )
        return task

    def approve_owner_gate(self, task_id: str, note: str = "") -> Task:
        task = self.tasks[task_id]
        task.owner_approved = True
        task.history.append(
            {
                "at": _now(),
                "actor": "owner",
                "from": task.status.value,
                "to": task.status.value,
                "note": note.strip() or "persetujuan pemilik dicatat",
                "evidence": [],
            }
        )
        return task

    def report(self) -> dict:
        counts = {status.value: 0 for status in Status}
        for task in self.tasks.values():
            counts[task.status.value] += 1
        return {
            "company": "AI MAKER DRACIN STUDIO",
            "counts": counts,
            "tasks": [task.to_dict() for task in self.tasks.values()],
        }

    def save(self, path: str | Path) -> None:
        Path(path).write_text(
            json.dumps(self.report(), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    @classmethod
    def load(cls, path: str | Path) -> "StudioWorkflow":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(Task.from_dict(item) for item in data["tasks"])


def create_episode_pipeline(episode_id: str, title: str) -> StudioWorkflow:
    """Rantai produksi satu episode dari naskah sampai persetujuan Boss AI."""
    wf = StudioWorkflow()
    steps = [
        ("memory", "Catatan proyek, keputusan, bukti, riwayat revisi", "ai_project_memory", [], False),
        ("script", "Ide, sinopsis, dialog, naskah", "ai_scriptwriter", [], False),
        ("director", "Shot list, kamera, kontinuitas", "ai_director", ["script"], False),
        ("character", "Character sheet, lokasi, konsistensi", "ai_character_designer", ["director"], False),
        ("image", "Keyframe adegan / prompt package gambar", "ai_scene_image_maker", ["character"], False),
        ("video", "Generate klip per adegan 9:16", "ai_video_generator", ["image"], True),
        ("voice", "Dialog Indonesia, emosi, lip-sync bila tersedia", "ai_voice_dubbing", ["video"], False),
        ("subtitle", "Subtitle Indonesia sinkron timing shot", "ai_subtitle_maker", ["voice"], False),
        ("editor", "Assembly, subtitle terbakar, musik berlisensi, ekspor 9:16", "ai_video_editor", ["subtitle"], False),
        ("qc", "QC video, dialog, subtitle, adegan terlewat", "ai_quality_control", ["editor"], False),
        ("boss_final", "Persetujuan akhir dan laporan pemilik", "boss_ai", ["qc"], False),
        ("publishing", "Paket publikasi; publish hanya atas persetujuan pemilik", "ai_publishing_manager", ["boss_final"], True),
    ]
    for suffix, step_title, owner, deps, gate in steps:
        wf.add(
            Task(
                id=f"{episode_id}-{suffix}",
                title=f"{title} — {step_title}",
                owner=owner,
                depends_on=[f"{episode_id}-{d}" for d in deps],
                requires_owner_approval=gate,
            )
        )
    return wf
