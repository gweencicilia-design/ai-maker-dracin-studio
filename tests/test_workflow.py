import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from workflow.engine import Status, StudioWorkflow, Task, WorkflowError

def studio_with(task):
    s = StudioWorkflow(); s.add(task); return s

class TestWorkflow(unittest.TestCase):
    def test_happy_path(self):
        s = studio_with(Task(id="a", title="Naskah", owner="dracin-story-writer"))
        s.transition("a", Status.WORKING, actor="dracin-story-writer")
        s.transition("a", Status.REVIEW, actor="dracin-story-writer", evidence=["naskah.md"])
        s.transition("a", Status.APPROVED, actor="boss_ai", evidence=["QC PASS"])
        s.transition("a", Status.COMPLETED, actor="boss_ai")
        self.assertEqual(s.tasks["a"].status, Status.COMPLETED)

    def test_invalid_transition_rejected(self):
        s = studio_with(Task(id="a", title="X", owner="dracin-story-writer"))
        with self.assertRaises(WorkflowError):
            s.transition("a", Status.COMPLETED, actor="boss_ai", evidence=["x"])

    def test_review_requires_evidence(self):
        s = studio_with(Task(id="a", title="X", owner="dracin-story-writer"))
        s.transition("a", Status.WORKING, actor="dracin-story-writer")
        with self.assertRaises(WorkflowError):
            s.transition("a", Status.REVIEW, actor="dracin-story-writer")

    def test_revision_requires_reason(self):
        s = studio_with(Task(id="a", title="X", owner="dracin-story-writer"))
        s.transition("a", Status.WORKING, actor="dracin-story-writer")
        s.transition("a", Status.REVIEW, actor="dracin-story-writer", evidence=["x.md"])
        with self.assertRaises(WorkflowError):
            s.transition("a", Status.REVISION, actor="boss_ai")
        s.transition("a", Status.REVISION, actor="boss_ai", note="dialog kurang emosional")
        self.assertEqual(s.tasks["a"].status, Status.REVISION)

    def test_no_self_approval(self):
        s = studio_with(Task(id="a", title="X", owner="boss_ai"))
        s.transition("a", Status.WORKING, actor="boss_ai")
        s.transition("a", Status.REVIEW, actor="boss_ai", evidence=["x.md"])
        with self.assertRaises(WorkflowError):
            s.transition("a", Status.APPROVED, actor="boss_ai", evidence=["ok"])

    def test_dependency_gate(self):
        s = StudioWorkflow()
        s.add(Task(id="naskah", title="Naskah", owner="dracin-story-writer"))
        s.add(Task(id="render", title="Render", owner="dracin-video-generator",
                   depends_on=["naskah"]))
        with self.assertRaises(WorkflowError):
            s.transition("render", Status.WORKING, actor="dracin-video-generator")

    def test_owner_credit_gate(self):
        s = studio_with(Task(id="r", title="Render Flow", owner="dracin-video-generator",
                             requires_owner_approval=True))
        with self.assertRaises(WorkflowError):
            s.transition("r", Status.WORKING, actor="dracin-video-generator")
        s.approve_owner_gate("r", note="pemilik menyetujui 50 kredit")
        s.transition("r", Status.WORKING, actor="dracin-video-generator")
        self.assertEqual(s.tasks["r"].status, Status.WORKING)

if __name__ == "__main__":
    unittest.main()
