#!/usr/bin/env python3
"""Tính lương tháng: bảo hiểm, thuế thu nhập cá nhân, thực lĩnh (người cư trú, hợp đồng từ 3 tháng).

python bang_luong.py luong.csv --tham-so tham_so.csv --cong-chuan 26 -o bang_luong.xlsx
luong.csv  : ma_nv, luong_thang, cong, phu_cap_chiu_thue, phu_cap_mien_thue, luong_dong_bh, phu_thuoc, vung, khau_tru_khac
   luong_thang trả theo cong / cong chuẩn; luong_dong_bh: mức đăng ký đóng bảo hiểm; vung: 1-4
   Tăng ca: phần chịu thuế ghi vào phu_cap_chiu_thue, phần được miễn ghi vào phu_cap_mien_thue
tham_so.csv: ten, gia_tri  (mức bảo hiểm, giảm trừ, lương tối thiểu; tệp mẫu áp dụng từ 01/01/2027, đổi khi có văn bản mới)
Không áp dụng cho: thử việc, hợp đồng dưới 3 tháng, người không cư trú (tính thuế theo cách khác).
"""
import argparse

from openpyxl import Workbook

from xlsx_chung import (TIEN, LoiDuLieu, an_toan, chay, chu, doc_bang, ghi_canh_bao, ghi_hang, hang_tieu_de, luu, so, tieu_de, trang_in)

BAC = [(10e6, 0.05), (30e6, 0.10), (60e6, 0.20), (100e6, 0.30), (float("inf"), 0.35)]
CAN = ["bhxh", "bhyt", "bhtn", "muc_tham_chieu", "giam_tru_ban_than", "giam_tru_phu_thuoc", "ltt_1", "ltt_2", "ltt_3", "ltt_4"]


def thue(tntt):
    t, duoi = 0.0, 0.0
    for tren, ty_le in BAC:
        t += max(min(tntt, tren) - duoi, 0) * ty_le
        duoi = tren
    return t


def tinh(luong, cong, chuan, pc_ct, pc_mt, dong_bh, phu_thuoc, vung, khac, ts):
    theo_cong = luong * cong / chuan
    bh = min(dong_bh, 20 * ts["muc_tham_chieu"]) * (ts["bhxh"] + ts["bhyt"]) / 100 + min(dong_bh, 20 * ts[f"ltt_{vung}"]) * ts["bhtn"] / 100
    tntt = max(theo_cong + pc_ct - bh - ts["giam_tru_ban_than"] - phu_thuoc * ts["giam_tru_phu_thuoc"], 0)
    t = thue(tntt)
    bh, t = round(bh), round(t)
    return theo_cong, bh, tntt, t, theo_cong + pc_ct + pc_mt - bh - t - khac


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("luong")
    p.add_argument("--tham-so", required=True)
    p.add_argument("--cong-chuan", type=float, required=True)
    p.add_argument("-o", "--ra", default="bang_luong.xlsx")
    a = p.parse_args()
    if a.cong_chuan <= 0:
        raise LoiDuLieu("--cong-chuan phải lớn hơn 0")
    ts = {chu(d, "ten"): so(d, "gia_tri") for d in doc_bang(a.tham_so, ["ten", "gia_tri"])}
    if thieu := [c for c in CAN if c not in ts]:
        raise LoiDuLieu(f"Tệp tham số thiếu: {', '.join(thieu)}")
    wb = Workbook()
    ws = wb.active
    ws.title = "Bảng lương"
    tsw = wb.create_sheet("Tham số")
    hang_tieu_de(tsw, 1, ["Tham số", "Giá trị"], [26, 16])
    for i, c in enumerate(CAN, 2):
        ghi_hang(tsw, i, [c, ts[c]], {2: "#,##0.##"})
    o = {c: f"'Tham số'!$B${i}" for i, c in enumerate(CAN, 2)}
    cot = ["Mã NV", "Lương tháng", "Công", "Lương theo công", "PC chịu thuế", "PC miễn thuế", "Lương đóng BH", "BH người LĐ", "Người PT", "TN tính thuế", "Thuế TNCN", "Khấu trừ khác", "Thực lĩnh"]
    tieu_de(ws, f"BẢNG LƯƠNG (công chuẩn {a.cong_chuan:g})", len(cot))
    hang_tieu_de(ws, 3, cot, [12] + [15, 8] + [15] * 5 + [9] + [15] * 4)
    cb, co, h = [], set(), 4
    for d in doc_bang(a.luong, ["ma_nv", "luong_thang", "cong", "luong_dong_bh", "phu_thuoc", "vung"]):
        m, vung = chu(d, "ma_nv"), chu(d, "vung")
        if m in co or vung not in ("1", "2", "3", "4"):
            raise LoiDuLieu(f"Dòng {d['_hang']}: mã nhân viên lặp hoặc vùng không phải 1-4")
        co.add(m)
        l, cong, bh_ = so(d, "luong_thang"), so(d, "cong"), so(d, "luong_dong_bh")
        ct, mt, pt, kh = (so(d, c, 0.0) for c in ("phu_cap_chiu_thue", "phu_cap_mien_thue", "phu_thuoc", "khau_tru_khac"))
        theo, bh, tntt, t, tl = tinh(l, cong, a.cong_chuan, ct, mt, bh_, pt, vung, kh, ts)
        ghi_hang(ws, h, [an_toan(m), l, cong, f"=B{h}*C{h}/{a.cong_chuan:g}", ct, mt, bh_,
                          f"=ROUND(MIN(G{h},20*{o['muc_tham_chieu']})*({o['bhxh']}+{o['bhyt']})/100+MIN(G{h},20*{o[f'ltt_{vung}']})*{o['bhtn']}/100,0)", pt,
                          f"=MAX(D{h}+E{h}-H{h}-{o['giam_tru_ban_than']}-I{h}*{o['giam_tru_phu_thuoc']},0)",
                          f"=ROUND(J{h}*0.05+MAX(J{h}-10000000,0)*0.05+MAX(J{h}-30000000,0)*0.1+MAX(J{h}-60000000,0)*0.1+MAX(J{h}-100000000,0)*0.05,0)", kh, f"=D{h}+E{h}+F{h}-H{h}-K{h}-L{h}"],
                 {k: TIEN for k in (2, 4, 5, 6, 7, 8, 10, 11, 12, 13)})
        print(f"  {m}: lương theo công {theo:,.0f}, bảo hiểm {bh:,.0f}, thuế {t:,.0f}, thực lĩnh {tl:,.0f}")
        if l < ts[f"ltt_{vung}"]:
            cb.append(f"{m}: lương tháng {l:,.0f} thấp hơn lương tối thiểu vùng {vung} ({ts[f'ltt_{vung}']:,.0f})")
        if 0 < bh_ < ts[f"ltt_{vung}"]:
            cb.append(f"{m}: lương đóng bảo hiểm thấp hơn lương tối thiểu vùng; kiểm tra lại")
        if bh_ == 0:
            cb.append(f"{m}: không đóng bảo hiểm tháng này; xác nhận lý do (nghỉ không lương từ 14 ngày làm việc, hưu trí...)")
        if cong > a.cong_chuan:
            cb.append(f"{m}: công {cong:g} vượt công chuẩn {a.cong_chuan:g}; phần làm thêm phải tính theo hệ số riêng")
        if kh:
            cb.append(f"{m}: có khấu trừ khác {kh:,.0f}; kiểm tra căn cứ, không dùng để phạt tiền")
        if tl < 0:
            cb.append(f"{m}: thực lĩnh âm")
        h += 1
    ghi_hang(ws, h, ["Cộng", *[f"=SUM({c}4:{c}{h - 1})" if c not in "CI" else None for c in "BCDEFGHIJKLM"]], {k: TIEN for k in range(2, 14)}, dam=True)
    ghi_canh_bao(ws, h + 2, cb)
    trang_in(ws)
    trang_in(tsw, ngang=False)
    luu(wb, a.ra)
    print(f"Đã ghi {a.ra}")


if __name__ == "__main__":
    chay(main)
