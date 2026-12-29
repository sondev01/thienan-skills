#!/usr/bin/env python3
"""Phân bổ nguồn lực giữa các dự án: tìm chỗ trùng và vị trí thiếu.

python nguon_luc.py phan_bo.csv --tu 2027-01-04 --so-tuan 26 -o nguon_luc.xlsx
Cột: nguon_luc (để trống nếu chưa có người), vai_tro, du_an, tu, den, pct  (tùy chọn: ghi_chu)
Không nêu --so-tuan thì tính đến hết dự án dài nhất.
"""
import argparse
import datetime as dt

from openpyxl import Workbook
from openpyxl.styles import Alignment, PatternFill

from xlsx_chung import (LoiDuLieu, an_toan, chay, chu, doc_bang, ghi_canh_bao, ghi_hang, hang_tieu_de, luu, ngay, so, tieu_de, trang_in)


def qua_tai(dot, nguong=100):
    """dot: [(từ, đến, %, dự án)] -> [(từ, đến, tổng %, [dự án])] các khoảng vượt ngưỡng, tính theo ngày."""
    moc = sorted({d for t, e, _, _ in dot for d in (t, e + dt.timedelta(1))})
    kq = []
    for a, b in zip(moc, moc[1:]):
        dang = [x for x in dot if x[0] <= a <= x[1]]
        tong = sum(x[2] for x in dang)
        if tong > nguong + 1e-9:
            da, cuoi = sorted({x[3] for x in dang}), b - dt.timedelta(1)
            if kq and kq[-1][1] + dt.timedelta(1) == a and kq[-1][2:] == (tong, da):
                kq[-1] = (kq[-1][0], cuoi, tong, da)
            else:
                kq.append((a, cuoi, tong, da))
    return kq


def cao_nhat(dot, a, b):
    """Tải cao nhất trong khoảng ngày [a, b]."""
    ngay_xet = {a} | {x[0] for x in dot if a <= x[0] <= b}
    return max(sum(x[2] for x in dot if x[0] <= d <= x[1]) for d in ngay_xet)


def can_co(dot, bd, kt):
    """dot: [(từ, đến, %, dự án, tên hoặc '')] của một vai trò -> [(từ, đến, cần quy ra người, số người có tên)]."""
    moc = sorted({bd, kt + dt.timedelta(1)} | {d for t, e, *_ in dot for d in (t, e + dt.timedelta(1)) if bd <= d <= kt})
    co, kq = len({x[4] for x in dot if x[4]}), []
    for a, b in zip(moc, moc[1:]):
        can = sum(x[2] for x in dot if x[0] <= a <= x[1]) / 100
        if kq and kq[-1][2] == can:
            kq[-1] = (kq[-1][0], b - dt.timedelta(1), can, co)
        else:
            kq.append((a, b - dt.timedelta(1), can, co))
    return kq


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("bang")
    p.add_argument("--tu", required=True)
    p.add_argument("--so-tuan", type=int, help="bỏ trống: đến hết dự án dài nhất")
    p.add_argument("-o", "--ra", default="nguon_luc.xlsx")
    a = p.parse_args()
    bd = ngay(a.tu)
    bang = doc_bang(a.bang, ["nguon_luc", "vai_tro", "du_an", "tu", "den", "pct"])
    if a.so_tuan is None:
        a.so_tuan = min(max((max(ngay(d["den"], f"Dòng {d['_hang']}") for d in bang) - bd).days // 7 + 1, 1), 156)
    if not 1 <= a.so_tuan <= 156:
        p.error("số tuần phải trong 1-156")
    kt = bd + dt.timedelta(7 * a.so_tuan - 1)
    nl, vt, thieu, vai, ghi = {}, {}, [], {}, []
    for d in bang:
        t, e, x = ngay(d["tu"]), ngay(d["den"]), so(d, "pct")
        if e < t or not 0 < x <= 100:
            raise LoiDuLieu(f"Dòng {d['_hang']}: ngày kết thúc trước ngày bắt đầu, hoặc pct ngoài 0-100")
        if e < bd or t > kt:
            continue
        dot = (max(t, bd), min(e, kt), x, chu(d, "du_an"))
        ten = chu(d, "nguon_luc")
        vai.setdefault(chu(d, "vai_tro"), []).append((*dot, ten))
        if chu(d, "ghi_chu"):
            ghi.append(f"{ten or 'Chưa có người'} - {chu(d, 'vai_tro')} - {dot[3]}: {chu(d, 'ghi_chu')}")
        if ten:
            nl.setdefault(ten, []).append(dot)
            vt.setdefault(ten, chu(d, "vai_tro"))
        else:
            thieu.append((chu(d, "vai_tro"), *dot))
    if not nl and not thieu:
        raise LoiDuLieu("Không có phân bổ nào trong khoảng thời gian đã chọn")

    wb = Workbook()
    ws = wb.active
    ws.title = "Trùng và thiếu"
    tieu_de(ws, f"XUNG ĐỘT NGUỒN LỰC {bd:%d/%m/%Y} - {kt:%d/%m/%Y}", 7)
    hang_tieu_de(ws, 3, ["Loại", "Nguồn lực", "Vai trò", "Từ", "Đến", "Tổng %", "Dự án"], [10, 28, 24, 12, 12, 9, 50])
    trung = sorted(((x, k) for k, v in nl.items() for x in qua_tai(v)), key=lambda y: (y[0][0], y[1]))
    h = 4
    for (t, e, s, da), k in trung:
        ghi_hang(ws, h, ["Trùng", an_toan(k), an_toan(vt[k]), t, e, s, an_toan(", ".join(da))], {4: "dd/mm/yyyy", 5: "dd/mm/yyyy"})
        h += 1
    for v, t, e, s, da in sorted(thieu, key=lambda y: y[1]):
        ghi_hang(ws, h, ["Thiếu", None, an_toan(v), t, e, s, an_toan(da)], {4: "dd/mm/yyyy", 5: "dd/mm/yyyy"})
        h += 1
    if h == 4:
        ws.cell(4, 1, "Không có xung đột")

    ngh = wb.create_sheet("Theo vai trò")
    tieu_de(ngh, "NHU CẦU SO VỚI SỐ NGƯỜI THEO VAI TRÒ", 6)
    hang_tieu_de(ngh, 3, ["Vai trò", "Từ", "Đến", "Cần (người)", "Đang có", "Thiếu"], [28, 12, 12, 12, 10, 10])
    dinh, i = [], 4
    for v in sorted(vai):
        x = can_co(vai[v], bd, kt)
        for t, e, can, co in x:
            ghi_hang(ngh, i, [an_toan(v), t, e, can, co, f"=MAX(D{i}-E{i},0)"], {2: "dd/mm/yyyy", 3: "dd/mm/yyyy", 4: "0.0", 6: "0.0"})
            i += 1
        t, e, can, co = max(x, key=lambda y: y[2])
        dinh.append((can - co, v, t, e, can, co))
    dinh.sort(key=lambda x: (-x[0], x[2]))
    ghi_hang(ngh, i + 1, ["Đang có = số người có tên trong bảng. Đủ tổng số vẫn có thể kẹt vì một người bị giao trùng."])
    cb = []
    nhieu = {v for v in vai if len({x[3] for x in vai[v]}) > 1}
    for da in sorted({x[3] for v in vai.values() for x in v}):
        vang = sorted(v for v in nhieu if da not in {x[3] for x in vai[v]})
        if vang:
            cb.append(f"Dự án {da} không có dòng nào cho: {', '.join(vang)}. Không cần, hay bảng còn sót?")
    ghi_canh_bao(ws, h + 2, cb)
    for j, t in enumerate(ghi, h + 3 + len(cb)):
        ws.cell(j, 1, an_toan("Ghi chú: " + t))

    nh = wb.create_sheet("Tải theo tuần")
    tuan = [bd + dt.timedelta(7 * k) for k in range(a.so_tuan)]
    hang_tieu_de(nh, 1, ["Nguồn lực", "Vai trò"] + [d.strftime("%d/%m") for d in tuan], [28, 22] + [6] * a.so_tuan)
    for k in range(a.so_tuan):
        nh.cell(1, 3 + k).alignment = Alignment(text_rotation=90, horizontal="center")
    for i, k in enumerate(sorted(nl, key=lambda x: (vt[x], x)), 2):
        tai = [cao_nhat(nl[k], d, d + dt.timedelta(6)) for d in tuan]
        ghi_hang(nh, i, [an_toan(k), an_toan(vt[k]), *[x or None for x in tai]], {j: "0" for j in range(3, 3 + a.so_tuan)})
        for j, x in enumerate(tai):
            if x:
                nh.cell(i, 3 + j).fill = PatternFill("solid", fgColor="F8CBAD" if x > 100 else "FFE699" if x > 80 else "C6E0B4")
    nh.freeze_panes = "C2"
    trang_in(ws)
    trang_in(nh)
    trang_in(ngh, ngang=False)
    luu(wb, a.ra)

    print(f"Đã ghi {a.ra}: {len(nl)} nguồn lực, {len({k for _, k in trung})} bị trùng, {len(thieu)} vị trí thiếu")
    for hut, v, t, e, can, co in dinh:
        print(f"  VAI TRÒ {v}: cao nhất cần {can:g} người ({t:%d/%m/%Y}-{e:%d/%m/%Y}), đang có {co}" + (f", THIẾU {hut:g}" if hut > 0 else ""))
    for t in ghi:
        print("  GHI CHÚ", t)
    for (t, e, s, da), k in trung:
        print(f"  TRÙNG {k} ({vt[k]}): {t:%d/%m/%Y}-{e:%d/%m/%Y} {s:g}% ở {', '.join(da)}")
    for v, t, e, s, da in sorted(thieu, key=lambda y: y[1]):
        print(f"  THIẾU {v} cho {da}: {t:%d/%m/%Y}-{e:%d/%m/%Y} {s:g}%")


if __name__ == "__main__":
    chay(main)
