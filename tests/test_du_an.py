"""python -m unittest discover tests"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

os.environ["KHONG_TINH_LAI"] = "1"
GOC = Path(__file__).resolve().parent.parent
PB = GOC / "phong-ban"
DS = json.loads((GOC / "phong-ban.json").read_text(encoding="utf-8"))["phong_ban"]
SK = sorted(PB.glob("*/skills/*"))


class DuAn(unittest.TestCase):
    def test_marketplace_khop(self):
        m = json.loads((GOC / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"]
        ten = [x["repo"] for x in DS]
        self.assertEqual([x["name"] for x in m], ten)
        self.assertEqual(sorted(p.name for p in PB.iterdir()), sorted(ten))
        for x in m:
            pj = json.loads((GOC / x["source"] / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
            self.assertEqual((pj["name"], pj["description"]), (x["name"], x["description"]))
        self.assertTrue(all(re.fullmatch(r"[0-9a-f]{40}", x["commit"]) for x in DS))

    def test_ten_skill_khong_trung(self):
        ten = [s.name for s in SK]
        self.assertEqual(sorted(ten), sorted(set(ten)))

    def test_skill_hop_le(self):
        for s in SK:
            with self.subTest(s.name):
                t = (s / "SKILL.md").read_text(encoding="utf-8")
                m = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", t)
                self.assertTrue(m and m[1] == s.name and 50 <= len(m[2]) <= 1024)
                for d in set(re.findall(r"(?:references|scripts)/[\w.-]+\.\w+", t)):
                    self.assertTrue((s / d).exists(), d)

    def test_danh_muc_du(self):
        t = (GOC / "DANH-MUC.md").read_text(encoding="utf-8")
        self.assertEqual([s.name for s in SK if f"`{s.name}`" not in t], [])

    def test_can_cu_dong_nhat(self):
        """Cùng một tệp căn cứ pháp lý phải giống nhau ở mọi phòng."""
        for ten in ("phap-ly-xay-dung.md", "phap-ly-quan-tri.md", "phap-ly-nghiep-vu.md"):
            self.assertLessEqual(len({f.read_bytes() for f in PB.glob(f"*/skills/*/references/{ten}")}), 1, ten)

    def test_cong_cu(self):
        da = set()
        for f in PB.glob("*/tests/cong_cu.json"):
            for sk, tep, ds in json.loads(f.read_text(encoding="utf-8")):
                s = f.parent.parent / "skills" / sk
                khoa = (tep, (s / "scripts" / tep).read_bytes(), (s / "scripts/xlsx_chung.py").read_bytes())
                if khoa in da:
                    continue
                da.add(khoa)
                with self.subTest(tep), tempfile.TemporaryDirectory() as t:
                    ra = [] if tep == "cham_thanh_toan.py" else ["-o", str(Path(t) / "r.xlsx")]
                    r = subprocess.run([sys.executable, f"scripts/{tep}", *ds, *ra], cwd=s, capture_output=True, text=True, encoding="utf-8")
                    self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
