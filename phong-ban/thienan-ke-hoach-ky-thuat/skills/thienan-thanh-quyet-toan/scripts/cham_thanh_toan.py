#!/usr/bin/env python3
"""Tính hạn thanh toán, số ngày chậm, lãi và mốc được tạm dừng theo điều khoản hợp đồng.

python cham_thanh_toan.py --nop 2026-11-02 --han-ngay 20 --so-tien 3850000000 --lai-ngay 0.03 \\
    --den 2026-12-29 --nghi 2026-11-24 --dung-sau 45 --bao-truoc 10
--han-ngay tính theo ngày LÀM VIỆC; hợp đồng ghi ngày lịch hoặc chỉ ghi "ngày" thì thêm --ngay-lich. Không rõ thì tính cả hai và nêu.
Ngày nộp không tính vào hạn. Ngày chậm đầu tiên là ngày liền sau hạn.
"""
import argparse
import datetime as dt

from xlsx_chung import chay, ngay

MOT = dt.timedelta(1)


def han_tra(nop, so_ngay, ngay_tuan=5, nghi=(), lich=False):
    if lich:
        return nop + so_ngay * MOT
    d = nop
    while so_ngay > 0:
        d += MOT
        if d.weekday() < ngay_tuan and d not in nghi:
            so_ngay -= 1
    return d


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--nop", required=True, help="ngày nộp đủ hồ sơ hợp lệ")
    p.add_argument("--han-ngay", type=int, required=True)
    p.add_argument("--ngay-lich", action="store_true", help="hạn tính theo ngày lịch")
    p.add_argument("--ngay-tuan", type=int, choices=[5, 6, 7], default=5)
    p.add_argument("--nghi", nargs="*", default=[], help="các ngày lễ trong khoảng tính")
    p.add_argument("--so-tien", type=float, required=True)
    p.add_argument("--lai-ngay", type=float, required=True, help="%% mỗi ngày theo hợp đồng")
    p.add_argument("--den", required=True, help="tính lãi đến hết ngày này")
    p.add_argument("--dung-sau", type=int, help="được dừng khi chậm QUÁ số ngày này")
    p.add_argument("--bao-truoc", type=int, default=0)
    a = p.parse_args()
    if a.han_ngay < 0 or a.so_tien <= 0 or a.lai_ngay < 0 or a.bao_truoc < 0 or (a.dung_sau is not None and a.dung_sau < 0):
        p.error("số ngày, số tiền hoặc lãi suất không hợp lệ")
    nop, den, nghi = ngay(a.nop), ngay(a.den), {ngay(x) for x in a.nghi}
    han = han_tra(nop, a.han_ngay, a.ngay_tuan, nghi, a.ngay_lich)
    cham = max((den - han).days, 0)
    print(f"Hạn thanh toán: {han:%d/%m/%Y}")
    print(f"Chậm đến hết {den:%d/%m/%Y}: {cham} ngày")
    print(f"Lãi: {a.so_tien:,.0f} x {a.lai_ngay:g}% x {cham} = {a.so_tien * a.lai_ngay / 100 * cham:,.0f}; mỗi ngày thêm {a.so_tien * a.lai_ngay / 100:,.0f}")
    if a.dung_sau is not None:
        moc = han + (a.dung_sau + 1) * MOT
        print(f"Chậm quá {a.dung_sau} ngày kể từ {moc:%d/%m/%Y}: {'ĐÃ ĐẠT' if den >= moc else 'CHƯA ĐẠT'}")
        print(f"Nếu báo đúng ngày đó, dừng sớm nhất {moc + (a.bao_truoc + 1) * MOT:%d/%m/%Y} (sau đủ {a.bao_truoc} ngày báo trước, nếu vẫn chưa trả)")
    d, bo_sot = nop, []
    while d <= han:
        if (d.month, d.day) in {(1, 1), (4, 30), (5, 1), (9, 2)} | ({(11, 24)} if d.year >= 2026 else set()) and d not in nghi:
            bo_sot.append(f"{d:%d/%m/%Y}")
        d += MOT
    if bo_sot and not a.ngay_lich:
        print("CẢNH BÁO: chưa khai ngày lễ", ", ".join(bo_sot))
    if not a.ngay_lich:
        print("Kiểm tra thêm Tết Nguyên đán, Giỗ Tổ, ngày nghỉ bù nếu nằm trong khoảng tính")


if __name__ == "__main__":
    chay(main)
