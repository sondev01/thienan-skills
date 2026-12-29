#!/usr/bin/env python3
"""Rà soát bảng dự toán có sẵn (đơn giá tổng hợp): lỗi nhân, lỗi cộng, trùng dòng, đơn vị 100m3, thiếu giá.

python ra_soat_du_toan.py du_toan.csv -o ra_soat.xlsx
Cột: cong_tac, dvt, khoi_luong, don_gia, thanh_tien   (tùy chọn: ma). Dòng CỘNG hoặc TỔNG để nguyên, công cụ tự nhận ra.
"""
import argparse
import re

from openpyxl import Workbook

from xlsx_chung import (KL, NEN_CANH_BAO, NEN_NHOM, TIEN, LoiDuLieu, an_toan, chay, chu, chuan_hoa, doc_bang, ghi_hang, hang_tieu_de, luu, so,
                        tieu_de, trang_in)


def ra_soat(dong):
    """dong: [(hàng, mã, tên, đvt, kl, đg, tt)], số trống là None -> [(hàng, vấn đề, ảnh hưởng tiền hoặc None, cách sửa)]."""
    loi, thay = [], {}
    tong = sum((x[4] or 0) * (x[5] or 0) for x in dong)
    for h, ma, ten, dvt, kl, dg, tt in dong:
        if kl is None or kl == 0:
            loi.append((h, f"{ten}: khối lượng trống hoặc bằng 0", None, "Bổ sung khối lượng"))
        if dg is None or dg == 0:
            loi.append((h, f"{ten}: chưa có đơn giá", None, "Bổ sung đơn giá có nguồn"))
        if None not in (kl, dg, tt) and abs(kl * dg - tt) > max(1, 1e-6 * abs(tt)):
            loi.append((h, f"{ten}: nhân sai, {kl:g} x {dg:,.0f} = {kl * dg:,.0f} nhưng ghi {tt:,.0f}", tt - kl * dg, "Dùng công thức"))
        if re.match(r"^100\s*(m|kg|md)", dvt.lower()) and kl and (kl >= 100 or (kl >= 10 and dg and kl * dg > 0.25 * tong)):
            loi.append((h, f"{ten}: đơn vị {dvt} mà khối lượng {kl:g}, tức {kl * 100:,.0f} đơn vị gốc"
                        + (". Nghi quên chia 100" if kl >= 100 else f", chiếm {kl * dg / tong:.0%} dự toán. Kiểm có quên chia 100 không"),
                        kl * dg * 0.99 if dg else None, f"Đối chiếu bản vẽ; nếu đúng là quên chia thì sửa thành {kl / 100:g}"))
        khoa = [("tên", chuan_hoa(ten), chuan_hoa(dvt), kl)] + ([("mã", chuan_hoa(ma), chuan_hoa(dvt), kl)] if chuan_hoa(ma) else [])
        trung = next((k for k in khoa if kl and k in thay), None)
        if trung:
            loi.append((h, f"{ten}: cùng {trung[0]}, đơn vị, khối lượng với dòng {thay[trung]}", kl * dg if dg else None, "Đối chiếu bản vẽ, nếu trùng thì bỏ một dòng"))
        for k in khoa:
            thay.setdefault(k, h)
    return sorted(loi, key=lambda x: (x[2] is None, -abs(x[2] or 0)))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("bang")
    p.add_argument("-o", "--ra", default="ra_soat.xlsx")
    a = p.parse_args()
    dong, tong = [], []
    for d in doc_bang(a.bang, ["cong_tac", "dvt", "khoi_luong", "don_gia", "thanh_tien"]):
        n = [so(d, c) if chu(d, c) else None for c in ("khoi_luong", "don_gia", "thanh_tien")]
        ten = chu(d, "cong_tac")
        if re.match(r"(tong|cong)(_|$)", chuan_hoa(ten)) and n[0] is None and n[1] is None:
            tong.append((d["_hang"], ten, n[2]))
        else:
            dong.append((d["_hang"], chu(d, "ma"), ten, chu(d, "dvt"), *n))
    if not dong:
        raise LoiDuLieu("Không có dòng công tác nào")
    loi = ra_soat(dong)
    dung = sum((x[4] or 0) * (x[5] or 0) for x in dong)
    cong = sum(x[6] or 0 for x in dong)
    if len(tong) == 1 and tong[0][2] is not None and abs(tong[0][2] - cong) > 1:
        loi.insert(0, (tong[0][0], f"Cộng sai: các dòng cộng lại {cong:,.0f} nhưng ghi {tong[0][2]:,.0f}", tong[0][2] - cong, "Dùng SUM"))

    wb = Workbook()
    ws = wb.active
    ws.title = "Vấn đề"
    tieu_de(ws, "RÀ SOÁT DỰ TOÁN", 4)
    hang_tieu_de(ws, 3, ["Dòng", "Vấn đề", "Ảnh hưởng (đồng, + đang thừa)", "Cách sửa"], [8, 80, 22, 50])
    for i, x in enumerate(loi, 4):
        ghi_hang(ws, i, [x[0], an_toan(x[1]), x[2] if x[2] is not None else "Chưa biết", x[3]], {3: TIEN})
    ct = wb.create_sheet("Tính lại")
    tieu_de(ct, "TÍNH LẠI TỪNG DÒNG, XẾP THEO GIÁ TRỊ", 9)
    hang_tieu_de(ct, 3, ["Dòng", "Mã", "Công tác", "ĐVT", "Khối lượng", "Đơn giá", "Thành tiền gốc", "Tính lại", "% tổng"], [8, 13, 48, 9, 13, 15, 18, 18, 9])
    xep, c = sorted(dong, key=lambda x: -((x[4] or 0) * (x[5] or 0))), 3 + len(dong)
    co = {x[0] for x in loi}
    for i, x in enumerate(xep, 4):
        ghi_hang(ct, i, [x[0], an_toan(x[1]), an_toan(x[2]), x[3], x[4], x[5], x[6], f"=E{i}*F{i}", f"=IF($H${c + 1}=0,0,H{i}/$H${c + 1})"],
                 {5: KL, 6: TIEN, 7: TIEN, 8: TIEN, 9: "0.0%"}, nen=NEN_CANH_BAO if x[0] in co else None)
    ghi_hang(ct, c + 1, [None, None, "CỘNG", None, None, None, f"=SUM(G4:G{c})", f"=SUM(H4:H{c})"], {7: TIEN, 8: TIEN}, dam=True, nen=NEN_NHOM)
    trang_in(ws)
    trang_in(ct)
    luu(wb, a.ra)
    print(f"Đã ghi {a.ra}: {len(dong)} dòng, {len(loi)} vấn đề. Cộng thành tiền {cong:,.0f}; tính lại theo khối lượng x đơn giá {dung:,.0f}")
    for x in loi:
        print(f"  Dòng {x[0]}: {x[1]}" + (f" | ảnh hưởng {x[2]:+,.0f}" if x[2] is not None else " | chưa biết ảnh hưởng"))
    tru = sum(x[2] for x in loi if x[2] and x[0] not in {t[0] for t in tong})
    if tru:
        print(f"  Tổng nếu mọi nghi vấn tính được tiền đều đúng là lỗi: {cong - tru:,.0f} (chưa gồm các dòng thiếu giá)")
    n = 0.0
    lon = []
    for x in xep:
        if dung and n < 0.8 * dung:
            lon.append(x[2])
            n += (x[4] or 0) * (x[5] or 0)
    print("  Dòng chiếm 80% giá trị, cần soát đơn giá trước:", "; ".join(lon))
    print("  Công cụ không kiểm được: thiếu công tác, đơn giá so thị trường, tỷ lệ chi phí, thuế, căn cứ pháp lý")


if __name__ == "__main__":
    chay(main)
