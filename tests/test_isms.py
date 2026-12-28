import pathlib
import shutil
import subprocess
import tempfile
import unittest


class TestISMSIntegrityEngine(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        shutil.copytree("data", self.tmp / "data")
        if pathlib.Path("05-internal-audit").exists():
            shutil.copytree("05-internal-audit", self.tmp / "05-internal-audit")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_check(self):
        return subprocess.run(
            ["python3", "scripts/check_isms.py", "--dir", str(self.tmp / "data")],
            capture_output=True,
            text=True,
        )

    def test_valid_reference_dataset_passes(self):
        res = self.run_check()
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("PASS:", res.stdout)

    def test_tampered_risk_score_fails(self):
        risks_file = self.tmp / "data" / "risks.csv"
        txt = risks_file.read_text(encoding="utf-8").replace(",4,5,20,Critical,", ",4,5,99,Critical,")
        risks_file.write_text(txt, encoding="utf-8")
        res = self.run_check()
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("bad score 99", res.stderr)

    def test_missing_clause_613f_signoff_fails(self):
        rtp_file = self.tmp / "data" / "rtp.csv"
        txt = rtp_file.read_text(encoding="utf-8").replace("CEO / Managing Director", "")
        rtp_file.write_text(txt, encoding="utf-8")
        res = self.run_check()
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Clause 6.1.3(f)", res.stderr)

    def test_missing_clause_75_document_approval_fails(self):
        doc_file = self.tmp / "data" / "document_control.csv"
        txt = doc_file.read_text(encoding="utf-8").replace("CEO / Board", "")
        doc_file.write_text(txt, encoding="utf-8")
        res = self.run_check()
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Clause 7.5 approved_by", res.stderr)

    def test_clause_92_auditor_independence_violation_fails(self):
        sched_file = self.tmp / "05-internal-audit" / "audit_schedule.csv"
        txt = sched_file.read_text(encoding="utf-8").replace("W. Kioko (Lead Auditor),Head of ICT", "Head of ICT,Head of ICT")
        sched_file.write_text(txt, encoding="utf-8")
        res = self.run_check()
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("ISO 19011 independence violation", res.stderr)

    def test_clause_92_auditor_three_cycle_rotation_violation_fails(self):
        sched_file = self.tmp / "05-internal-audit" / "audit_schedule.csv"
        txt = sched_file.read_text(encoding="utf-8")
        txt = txt.replace("A. Mwangi (Peer Auditor),Head of ICT", "W. Kioko (Lead Auditor),Head of ICT")
        txt = txt.replace("External CISA / Lead Auditor,Head of ICT", "W. Kioko (Lead Auditor),Head of ICT")
        sched_file.write_text(txt, encoding="utf-8")
        res = self.run_check()
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("auditor rotation violation", res.stderr)

    def test_shallow_root_cause_blocked_by_importer(self):
        bad_csv = self.tmp / "bad_finding.csv"
        bad_csv.write_text(
            "grade,clause_or_control,risk_id,finding,root_cause,corrective_action,due_date\n"
            "Minor,A.5.18,RSK-01,Late revocation,human error,Fix workflow,2027-04-01\n",
            encoding="utf-8",
        )
        res = subprocess.run(
            ["python3", "scripts/import_findings.py", str(bad_csv), "--kit", str(self.tmp / "data")],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("root_cause", res.stderr)

    def test_audit_summary_scorecard_generates_cleanly(self):
        res = subprocess.run(
            ["python3", "scripts/audit_summary.py", "--dir", str(self.tmp / "data")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("Stage 1 Gate Verdict:", res.stdout)
        self.assertIn("Clause 6.2 Information Security Objectives", res.stdout)

    def test_multi_sector_scaffolding_and_soa_sync(self):
        client_dir = self.tmp / "fintech-client"
        r1 = subprocess.run(
            ["python3", "scripts/init_engagement.py", "--client", "Test Fintech", "--sector", "fintech", "--dest", str(client_dir)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(r1.returncode, 0, r1.stderr)
        r2 = subprocess.run(
            ["python3", "scripts/build_soa.py", "--sector", "fintech", "--template", "data/soa.csv", "--risks", str(client_dir / "risks.csv"), "--out", str(client_dir / "soa.csv")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(r2.returncode, 0, r2.stderr)
        r3 = subprocess.run(
            ["python3", "scripts/check_isms.py", "--dir", str(client_dir)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(r3.returncode, 0, r3.stderr)


if __name__ == "__main__":
    unittest.main()
