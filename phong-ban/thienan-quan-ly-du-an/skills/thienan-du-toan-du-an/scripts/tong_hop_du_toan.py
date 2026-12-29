#!/usr/bin/env python3
"""Tổng hợp dự toán chi phí xây dựng theo trình tự Bảng 3.8 Phụ lục III Thông tư 36/2026/TT-BXD.

python tong_hop_du_toan.py cong_tac.csv --chi-phi-chung 7.3 --ty-le-tt 2.5 --thu-nhap 5.5 \\
    --vat 10 --nha-tam 1.1 -o du_toan.xlsx
(các con số trên chỉ minh họa cú pháp)

Cột: ma, cong_tac, dvt, khoi_luong, vl, nc, m   (vl/nc/m là ĐƠN GIÁ cho 1 đơn vị, đồng)
Mọi tỷ lệ đều nhập theo %, không có giá trị mặc định: phải tra bảng định mức cho đúng loại công trình.
"""
import argparse

from openpyxl import Workbook

from xlsx_chung import (KL, NEN_NHAP, NEN_NHOM, TIEN, an_toan, chay, chu, doc_bang, ghi_hang,
                        hang_tieu_de, luu, so, tieu_de, trang_in)


def tinh(vl, nc, m, chung, tt, tn, vat, nha_tam, co_so="T"):
    t = vl + nc + m
    c = (t if co_so == "T" else nc) * chung / 100
    gt = c + t * tt / 100
    tl = (t + gt) * tn / 100
    truoc = t + gt + tl
    return {"T": t, "C": c, "TT": t * tt / 100, "GT": gt, "TL": tl, "truoc_thue": truoc,
            "vat": truoc * vat / 100, "sau_thue": truoc * (1 + vat / 100),
            "nha_tam": truoc * nha_tam / 100 * (1 + vat / 100)}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("bang")
    p.add_argument("-o", "--ra", default="du_toan.xlsx")
    p.add_argument("--cong-trinh", default="")
    p.add_argument("--chi-phi-chung", type=float, required=True, help="%% chi phí chung")
    p.add_argument("--co-so-chung", choices=["T", "NC"], default="T", help="tính trên chi phí trực tiếp (T) hay nhân công (NC)")
    p.add_argument("--ty-le-tt", type=float, required=True, help="%% công việc không xác định được khối lượng từ thiết kế")
    p.add_argument("--thu-nhap", type=float, required=True, help="%% thu nhập chịu thuế tính trước")
    p.add_argument("--vat", type=float, required=True, help="%% thuế GTGT")
    p.add_argument("--nha-tam", type=float, required=True, help="%% nhà tạm (0 nếu lập dự toán riêng)")
    a = p.parse_args()
    ty_le = {"chi phí chung": a.chi_phi_chung, "TT": a.ty_le_tt, "thu nhập": a.thu_nhap, "VAT": a.vat, "nhà tạm": a.nha_tam}
    for ten, v in ty_le.items():
        if not 0 <= v <= 100:
            p.error(f"tỷ lệ {ten} phải nằm trong 0-100 (đang là {v})")

    bang = doc_bang(a.bang, ["cong_tac", "dvt", "khoi_luong", "vl", "nc", "m"])
    wb = Workbook()
    ct = wb.active
    ct.title = "Chi tiết"
    tieu_de(ct, f"BẢNG DỰ TOÁN CHI TIẾT {a.cong_trinh}".strip(), 11)
    hang_tieu_de(ct, 3, ["STT", "Mã hiệu", "Công tác", "ĐVT", "Khối lượng", "ĐG vật liệu", "ĐG nhân công", "ĐG máy",
                         "TT vật liệu", "TT nhân công", "TT máy"], [6, 13, 48, 8, 12, 14, 14, 14, 17, 17, 17])
    tong, canh_bao = [0.0, 0.0, 0.0], []
    for i, d in enumerate(bang, 4):
        kl = so(d, "khoi_luong")
        g = [so(d, c, 0.0) for c in ("vl", "nc", "m")]
        if sum(g) == 0:
            canh_bao.append(f"Dòng {d['_hang']} ({chu(d, 'cong_tac')}): chưa có đơn giá")
        if kl == 0:
            canh_bao.append(f"Dòng {d['_hang']} ({chu(d, 'cong_tac')}): khối lượng bằng 0")
        tong = [x + kl * y for x, y in zip(tong, g)]
        ghi_hang(ct, i, [i - 3, an_toan(chu(d, "ma")), an_toan(chu(d, "cong_tac")), chu(d, "dvt"), kl, *g,
                         f"=E{i}*F{i}", f"=E{i}*G{i}", f"=E{i}*H{i}"],
                 {5: KL} | {k: TIEN for k in range(6, 12)})
    cuoi = 3 + len(bang)
    ghi_hang(ct, cuoi + 1, [None, None, "CỘNG", None, None, None, None, None]
             + [f"=SUM({c}4:{c}{cuoi})" for c in "IJK"], {9: TIEN, 10: TIEN, 11: TIEN}, dam=True, nen=NEN_NHOM)
    tg = f"'Chi tiết'!{{}}{cuoi + 1}"

    th = wb.create_sheet("Tổng hợp", 0)
    tieu_de(th, f"TỔNG HỢP DỰ TOÁN CHI PHÍ XÂY DỰNG {a.cong_trinh}".strip(), 6)
    hang_tieu_de(th, 3, ["STT", "Khoản mục", "Cách tính", "Tỷ lệ (%)", "Giá trị (đồng)", "Ký hiệu"], [6, 52, 30, 11, 22, 11])
    dong = [
        ("I", "Chi phí trực tiếp", "VL + NC + M", None, "=SUM(E5:E7)", "T", 1),
        (1, "Chi phí vật liệu", "", None, "=" + tg.format("I"), "VL", 0),
        (2, "Chi phí nhân công", "", None, "=" + tg.format("J"), "NC", 0),
        (3, "Chi phí máy thi công", "", None, "=" + tg.format("K"), "M", 0),
        ("II", "Chi phí gián tiếp", "C + TT", None, "=E9+E10", "GT", 1),
        (1, "Chi phí chung", f"{a.co_so_chung} x tỷ lệ", a.chi_phi_chung, f"=E{4 if a.co_so_chung == 'T' else 6}*D9/100", "C", 0),
        (2, "Công việc không xác định được khối lượng từ thiết kế", "T x tỷ lệ", a.ty_le_tt, "=E4*D10/100", "TT", 0),
        ("III", "Thu nhập chịu thuế tính trước", "(T + GT) x tỷ lệ", a.thu_nhap, "=(E4+E8)*D11/100", "TL", 1),
        ("", "Chi phí xây dựng trước thuế", "T + GT + TL", None, "=E4+E8+E11", "G_XDTT", 1),
        ("IV", "Thuế giá trị gia tăng", "G_XDTT x thuế suất", a.vat, "=E12*D13/100", "GTGT", 1),
        ("", "Chi phí xây dựng sau thuế", "G_XDTT + GTGT", None, "=E12+E13", "G_XD", 1),
        ("V", "Nhà tạm để ở và điều hành thi công", "G_XDTT x tỷ lệ x (1 + thuế suất)", a.nha_tam, "=E12*D15/100*(1+D13/100)", "LT", 1),
        ("", "TỔNG CỘNG", "G_XD + LT", None, "=ROUND(E14+E15,0)", "", 1),
    ]
    for i, (*gt, dam) in enumerate(dong, 4):
        ghi_hang(th, i, gt, {4: "0.00##", 5: TIEN}, dam=bool(dam), nen=NEN_NHOM if dam else None)
        if gt[3] is not None:
            th.cell(i, 4).fill = NEN_NHAP
    th["B18"] = "Ô vàng là tỷ lệ nhập tay. Ghi rõ bảng định mức đã tra trước khi trình duyệt."
    th["B19"] = "Chưa gồm thiết bị, quản lý dự án, tư vấn, chi phí khác và dự phòng."
    trang_in(th, ngang=False)
    trang_in(ct)
    luu(wb, a.ra)

    k = tinh(*tong, a.chi_phi_chung, a.ty_le_tt, a.thu_nhap, a.vat, a.nha_tam, a.co_so_chung)
    print(f"Đã ghi {a.ra}: {len(bang)} công tác")
    for ten, khoa in [("Trực tiếp T", "T"), ("Gián tiếp GT", "GT"), ("Thu nhập TL", "TL"), ("Trước thuế", "truoc_thue"),
                      ("Sau thuế", "sau_thue"), ("Nhà tạm", "nha_tam")]:
        print(f"  {ten:<14}{k[khoa]:>22,.0f}")
    print(f"  {'Tổng cộng':<14}{k['sau_thue'] + k['nha_tam']:>22,.0f}")
    for c in canh_bao:
        print("CẢNH BÁO:", c)


if __name__ == "__main__":
    chay(main)
