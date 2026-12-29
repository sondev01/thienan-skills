#!/usr/bin/env python3
"""Lấy bản mới của các repo phòng ban vào phong-ban/, dựng lại marketplace và danh mục.

python tools/cap_nhat.py --tu /thu/muc/chua/cac/repo   lấy từ các repo đã clone sẵn cạnh nhau
python tools/cap_nhat.py                               tự clone từ GitHub (máy phải có quyền đọc)
python tools/cap_nhat.py thienan-ke-toan               chỉ cập nhật phòng nêu tên

Repo phòng ban là bản gốc. Không sửa trực tiếp trong phong-ban/: lần cập nhật sau sẽ ghi đè.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
LAY = (".claude-plugin/plugin.json", "skills", "tests/cong_cu.json", "kiem-thu", "README.md", "CHANGELOG.md")


def doc(f):
    return json.loads((GOC / f).read_text(encoding="utf-8"))


def ghi(f, d):
    (GOC / f).write_text(d if isinstance(d, str) else json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def git(thu_muc, *a):
    return subprocess.run(["git", "-C", str(thu_muc), *a], check=True, capture_output=True, text=True).stdout.strip()


def lay_phong(nguon, dich):
    if not (nguon / ".claude-plugin/plugin.json").exists():
        raise FileNotFoundError(f"{nguon} không phải repo phòng ban")
    if dich.exists():
        shutil.rmtree(dich)
    for x in LAY:
        a, b = nguon / x, dich / x
        if a.is_dir():
            shutil.copytree(a, b, ignore=shutil.ignore_patterns("__pycache__"))
        elif a.exists():
            b.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(a, b)


def mo_ta(skill):
    dau = (skill / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
    return next(d[13:].strip() for d in dau.splitlines() if d.startswith("description: "))


def dung_lai():
    ds, plugin, dong = doc("phong-ban.json"), [], []
    for p in ds["phong_ban"]:
        t = GOC / "phong-ban" / p["repo"]
        if not t.exists():
            continue
        pj = json.loads((t / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        plugin.append({"name": p["repo"], "source": f"./phong-ban/{p['repo']}", "description": pj["description"], "category": p["khoi"]})
        dong.append(f"\n## {p['ten']}\n\nGói `{p['repo']}`, phiên bản {pj['version']}\n\n| Skill | Dùng khi |\n|---|---|")
        for s in sorted((t / "skills").iterdir()):
            m = mo_ta(s)
            dong.append(f"| `{s.name}` | {m.split('Dùng khi ', 1)[-1].rstrip('.').replace('|', '/')} |")
    ghi(".claude-plugin/marketplace.json", {"name": "thienan-skills", "owner": {"name": "Thiên Ân"},
                                            "metadata": {"description": f"Bộ skill theo vị trí của {len(plugin)} phòng ban"}, "plugins": plugin})
    ghi("DANH-MUC.md", "# Danh mục skill theo phòng ban\n\nTệp do `tools/cap_nhat.py` tạo, không sửa tay.\n" + "\n".join(dong) + "\n")
    return len(plugin)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("phong", nargs="*")
    p.add_argument("--tu", type=Path)
    a = p.parse_args()
    ds = doc("phong-ban.json")
    ten = [x["repo"] for x in ds["phong_ban"]]
    if la := set(a.phong) - set(ten):
        sys.exit(f"LỖI: không có phòng {', '.join(sorted(la))} trong phong-ban.json")
    with tempfile.TemporaryDirectory() as tam:
        for x in ds["phong_ban"]:
            r = x["repo"]
            if a.phong and r not in a.phong:
                continue
            nguon = a.tu / r if a.tu else Path(tam) / r
            try:
                if not a.tu:
                    subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{ds['chu_so_huu']}/{r}", str(nguon)], check=True)
                elif git(nguon, "status", "--porcelain"):
                    sys.exit(f"LỖI: {r} còn thay đổi chưa commit")
                lay_phong(nguon, GOC / "phong-ban" / r)
                x["commit"] = git(nguon, "rev-parse", "HEAD")
            except (FileNotFoundError, subprocess.CalledProcessError) as e:
                sys.exit(f"LỖI ở {r}: {e}")
            print(f"{r} {x['commit'][:7]}")
    ghi("phong-ban.json", ds)
    print(f"Đã dựng lại marketplace: {dung_lai()} gói")


if __name__ == "__main__":
    main()
