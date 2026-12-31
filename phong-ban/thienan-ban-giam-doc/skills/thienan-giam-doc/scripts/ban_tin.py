#!/usr/bin/env python3
"""Đọc sổ điều hành, chấm điểm công trình, dò tiền thiếu, lập bản tin Giám đốc.

python ban_tin.py so_dieu_hanh.xlsx --ngay 2027-01-11 -o ban_tin.xlsx
Sổ: tệp .xlsx tải từ thư mục Google Drive hoặc gửi kèm, theo mẫu assets/mau_so_dieu_hanh.xlsx (trang Công trình, Thu chi, Việc giao, Hạn, Quyết định, Cài đặt).
Đọc sổ qua kết nối Google Sheets thì lưu thành .json: {"Công trình": [[tiêu đề...], [dòng 1...], ...], "Thu chi": [...]} rồi chạy như trên.
Điểm 100 chỉ dùng cho công trình nhận thầu. Thiếu một tiêu chí thì không chấm. Số quá cũ thì ghi SỐ CŨ, không kết luận.
Không có --ngay thì lấy hôm nay. Mức báo động lấy ở trang Cài đặt.
Sổ có thêm trang Công nợ, Phát sinh, Việc sắp tới, Nhân sự chủ chốt, "Vật tư, mua sắm", Chỉ tiêu phòng thì báo thêm các phần đó; chưa có thì nói là chưa có số.
Phân tích xong: lập ket_luan.json theo mẫu assets/mau_ket_luan.json rồi chạy lại, thêm --ket-luan ket_luan.json --ghi-vao so_dieu_hanh.xlsx, để ghi trang Kết luận vào sổ cho Duet báo cáo.
"""
import argparse
import datetime as dt
import json
import re

from openpyxl import Workbook, load_workbook

from theo_doi_them import KET_LUAN, MUC_THEM, TRANG_THEM, doc_ket_luan, ghi_ket_luan, tat_ca
from xlsx_chung import NEN_CANH_BAO, NEN_NHAP, NEN_NHOM, LoiDuLieu, an_toan, chay, chuan_hoa, ghi_hang, hang_tieu_de, luu, ngay, tieu_de, trang_in

TRANG = ("cong_trinh", "thu_chi", "viec_giao", "han", "quyet_dinh", "cai_dat")
MAC_DINH = {"muc_tien_toi_thieu": 0, "cham_vang": 5, "cham_do": 10, "so_lieu_cu_sau_ngay": 10, "nhac_truoc_ngay": 3,
            "nhac_truoc_han_hop_dong_ngay": 14, "so_viec_toi_da_moi_tin": 5, "xem_tien_truoc_ngay": 30, "gio_gui_zalo": 7, **MUC_THEM}

TAT = {"cc": "chung_cu", "nx": "nha_xuong", "bv": "benh_vien", "kcn": "khu_cong_nghiep", "ccn": "cum_cong_nghiep", "kdc": "khu_dan_cu", "kdt": "khu_do_thi", "th": "truong_hoc"}


def khoa_ten(v):
    """Khóa so tên công trình: bỏ dấu, bỏ chữ 'công trình' đứng đầu, mở chữ viết tắt."""
    x = chuan_hoa(v).split("_")
    x = x[2:] if x[:2] == ["cong", "trinh"] and len(x) > 2 else x
    return "_".join([TAT.get(x[0], x[0])] + x[1:])


def doc_so(f):
    if str(f).lower().endswith(".json"):
        with open(f, encoding="utf-8-sig") as t:
            goc = json.load(t)
    else:
        goc = {ws.title: [list(r) for r in ws.iter_rows(values_only=True)] for ws in load_workbook(f, data_only=True)}
    kq = {}
    for ten, hang in goc.items():
        k = chuan_hoa(ten)
        if k not in TRANG + tuple(TRANG_THEM) + ("can_xac_nhan", "ket_luan") or not hang:
            continue
        cot = [chuan_hoa(c) for c in hang[0]]
        kq[k] = [{"_hang": i, **{c: r[j] if j < len(r) else None for j, c in enumerate(cot) if c}}
                 for i, r in enumerate(hang[1:], 2) if any(str(v or "").strip() for v in r)]
    thieu = [t for t in TRANG if t not in kq]
    if thieu:
        raise LoiDuLieu(f"{f}: thiếu trang {', '.join(thieu)}. Dùng mẫu assets/mau_so_dieu_hanh.xlsx")
    return kq


class Doc:
    """Đọc ô; ô sai thì ghi lỗi và coi như trống, để một dòng hỏng không làm mất cả bản tin."""

    def __init__(self):
        self.loi = []

    def so(self, d, cot, trang, pct=False):
        v = d.get(cot)
        if v is None or str(v).strip() == "":
            return None
        if isinstance(v, str):
            s = v.strip().rstrip("%").strip()
            if not re.fullmatch(r"-?\d+(\.\d{1,2})?", s):
                self.loi.append(f"{trang} dòng {d['_hang']}: '{v.strip()}' không đọc được là số")
                return None
            v = float(s)
        if pct and 0 < v < 1:
            self.loi.append(f"{trang} dòng {d['_hang']}: gõ 60 cho 60%, không để dạng phần trăm")
            return None
        if v < 0 and trang != "Cài đặt" or pct and v > 100:
            self.loi.append(f"{trang} dòng {d['_hang']}: {v:g} không hợp lệ ở cột này")
            return None
        if pct and v == 1:
            self.loi.append(f"{trang} dòng {d['_hang']}: đang hiểu là 1%, nếu là 100% thì gõ 100")
        return float(v)

    def ngay(self, d, cot, trang):
        v = d.get(cot)
        if v is None or str(v).strip() == "":
            return None
        try:
            return ngay(str(v)[:10] if isinstance(v, str) else v)
        except LoiDuLieu:
            self.loi.append(f"{trang} dòng {d['_hang']}: '{v}' không đọc được là ngày")
            return None


def c(d, cot):
    v = d.get(cot)
    return "" if v is None else str(int(v) if isinstance(v, float) and v.is_integer() else v).strip()


def ten_ct(d):
    return gon(c(d, "cong_trinh")) or f"dòng {d['_hang']} chưa ghi tên"


def gon(s):
    return s if len(s) <= 110 else s[:107] + "..."


def cai_dat(ds, r):
    k = dict(MAC_DINH)
    for d in ds:
        m = chuan_hoa(c(d, "muc"))
        if m == "ngay_chot_so_du":
            k[m] = r.ngay(d, "gia_tri", "Cài đặt")
        elif m == "don_vi_tien":
            k[m] = c(d, "gia_tri")
        elif m:
            v = r.so(d, "gia_tri", "Cài đặt")
            if v is not None and v <= 0 and m in MAC_DINH and m not in ("muc_tien_toi_thieu", "san_luong_can_moi_thang"):
                r.loi.append(f"Cài đặt dòng {d['_hang']}: phải lớn hơn 0, đang dùng mức mặc định {MAC_DINH[m]}")
            elif v is not None:
                k[m] = v
    return k


def cong_trinh(d, k, nay, r):
    t, s = "Công trình", lambda cot, pct=False: r.so(d, cot, "Công trình", pct)
    ten, loai = ten_ct(d), chuan_hoa(c(d, "loai"))
    hd, von, kh, tt, chi, uoc = s("gia_hop_dong"), s("gia_von_ke_hoach"), s("ke_hoach", True), s("thuc_te", True), s("chi_phi_da_chi"), s("uoc_chi_con_lai")
    nt, thu, truoc = s("da_nghiem_thu"), s("da_thu"), s("diem_ky_truoc")
    at, pl, nl = (chuan_hoa(c(d, x)) for x in ("an_toan_chat_luong", "phap_ly", "nguon_luc"))
    chot = r.ngay(d, "ngay_chot", t)
    if chot and chot > nay:
        r.loi.append(f"{t} dòng {d['_hang']}: ngày chốt ở tương lai")
        chot = None
    if loai not in ("nhan_thau", "dau_tu"):
        r.loi.append(f"{t} dòng {d['_hang']}: chưa chọn Loại, đang coi là nhận thầu")
    if nt is not None and thu is not None and thu > nt:
        r.loi.append(f"{t} dòng {d['_hang']}: đã thu lớn hơn đã nghiệm thu, kiểm có lẫn tiền tạm ứng không")
    chua_lam = kh == 0 and tt == 0
    diem, thieu, do, vang = {}, [], [], []
    lai = lai_kh = None
    if loai != "dau_tu":
        cpi = von * tt / 100 / chi if von and tt and chi else None
        cuoi = chi + uoc if chi is not None and uoc is not None else (von / cpi if cpi and tt >= 10 else None)
        if hd is not None and cuoi is not None:
            lai = hd - cuoi
        if hd is not None and von is not None:
            lai_kh = hd - von
        if lai is None or lai_kh is None or lai_kh <= 0:
            thieu.append("lãi dự báo")
        else:
            diem["Lãi dự báo"] = 25 * max(0, min(1, lai / lai_kh))
        if lai is not None and lai < 0:
            do.append("dự báo lỗ")
        elif lai is not None and lai_kh and lai_kh > 0 and lai < 0.5 * lai_kh:
            (do if lai < 0.2 * lai_kh else vang).append(f"lãi dự báo chỉ còn {int(100 * lai / lai_kh + 0.5)}% kế hoạch")
        if uoc is not None and cpi and tt >= 10 and hd is not None and hd - von / cpi < min(0, lai):
            vang.append(f"ước chi còn lại có thể thấp, theo đà chi hiện tại thì lỗ khoảng {von / cpi - hd:,.0f}")
        lam = hd * tt / 100 if hd and tt else None
        if lam and nt is not None and thu is not None:
            diem["Tiền"] = 10 * min(1, nt / lam) + 10 * (min(1, thu / nt) if nt else 0)
            if nt < 0.7 * lam:
                vang.append("làm nhiều nhưng nghiệm thu ít")
        else:
            thieu.append("nghiệm thu, đã thu")
    cham = kh - tt if kh is not None and tt is not None else None
    if cham is None:
        thieu.append("tiến độ")
    else:
        diem["Tiến độ"] = 20 * max(0, min(1, 1 - cham / (2 * k["cham_do"])))
        if cham >= k["cham_do"] or cham >= k["cham_vang"] and tt < 0.5 * kh:
            do.append(f"chậm {cham:g}%")
        elif cham >= k["cham_vang"]:
            vang.append(f"chậm {cham:g}%")
    for ten_tc, v, bang, nang in (("An toàn, chất lượng", at, {"tot": 15, "can_xu_ly": 8, "nghiem_trong": 0}, "an toàn, chất lượng nghiêm trọng"),
                                  ("Pháp lý", pl, {"du": 10, "dang_cho": 5, "thieu": 0}, "thiếu pháp lý"),
                                  ("Nguồn lực", nl, {"du": 10, "cang": 5, "thieu": 0}, "")):
        if v not in bang:
            thieu.append(ten_tc.lower())
            continue
        diem[ten_tc] = bang[v]
        if bang[v] == 0:
            (do if nang and not (chua_lam and ten_tc == "Pháp lý") else vang).append(nang or "thiếu người, máy")
    tong = int(sum(diem.values()) + 0.5) if not thieu and not chua_lam and loai != "dau_tu" else None
    if tong is not None and truoc is not None and truoc - tong >= 10:
        vang.append(f"điểm giảm {truoc - tong:g} so với kỳ trước")
    cu = chot is None or (nay - chot).days > k["so_lieu_cu_sau_ngay"]
    # Dấu hiệu đỏ thì đỏ ngay, kể cả khi số đã cũ: số cũ không được che việc nặng.
    if do:
        mau = "ĐỎ"
    elif chua_lam:
        mau, thieu = "CHƯA KHỞI CÔNG", []
    elif cu:
        mau = "SỐ CŨ"
    elif tong is not None and tong < 50:
        mau = "ĐỎ"
    elif vang or (tong is not None and tong < 70):
        mau = "VÀNG"
    else:
        mau = "CHƯA ĐỦ SỐ" if thieu else "XANH"
    return {"ten": ten, "loai": loai, "mau": mau, "diem": tong, "chi_tiet": diem, "do": do, "vang": vang, "thieu": thieu, "cu": cu,
            "chot": chot, "lai": lai, "lai_kh": lai_kh, "cham": cham, "nguoi": c(d, "nguoi_phu_trach"), "truoc": truoc}


def tien(ds, k, nay, r):
    """Số dư từng ngày. Khoản thu quá hạn chưa về không được tính; khoản chi quá hạn coi như phải trả hôm nay."""
    dau, moc = k.get("so_du_tien"), k.get("ngay_chot_so_du")
    cuoi, viec, qua_thu, qua_chi = nay + dt.timedelta(int(k["xem_tien_truoc_ngay"])), {}, [], []
    for d in ds:
        if chuan_hoa(c(d, "da_xong")) == "co":
            continue
        n, t, loai = r.ngay(d, "ngay", "Thu chi"), r.so(d, "so_tien", "Thu chi"), chuan_hoa(c(d, "thu_chi"))
        if n is None or t is None or loai not in ("thu", "chi"):
            r.loi.append(f"Thu chi dòng {d['_hang']}: thiếu ngày, số tiền hoặc chưa ghi Thu/Chi")
            continue
        if loai == "thu" and n < nay:
            qua_thu.append((n, c(d, "noi_dung"), t, c(d, "nguoi_phu_trach")))
            continue
        if n < nay:
            qua_chi.append((n, c(d, "noi_dung"), t, c(d, "nguoi_phu_trach")))
        n = max(n, nay)
        if n <= cuoi:
            o = viec.setdefault(n, [0.0, 0.0, 0.0])
            o[0 if loai == "chi" else (1 if chuan_hoa(c(d, "chac_chan")) == "co" else 2)] += t
    kq = {"co": dau is not None, "qua_thu": sorted(qua_thu), "qua_chi": sorted(qua_chi), "cu": moc is None or (nay - moc).days > 3, "moc": moc}
    if dau is None:
        return kq
    for ten, dem_ca in (("co_so", True), ("than_trong", False)):
        du, thap, ngay_thap, thieu, duoi = dau, dau, nay, nay if dau < k["muc_tien_toi_thieu"] else None, []
        for n in sorted(viec):
            chi, chac, chua = viec[n]
            du -= chi  # trong ngày coi như chi trước, thu sau
            if du < thap:
                thap, ngay_thap = du, n
            if du < k["muc_tien_toi_thieu"]:
                thieu = thieu or n
                duoi.append((n, du, du + chac + (chua if dem_ca else 0)))
            du += chac + (chua if dem_ca else 0)
        kq[ten] = {"thieu": thieu, "thap": thap, "ngay_thap": ngay_thap, "duoi": duoi}
    return kq


def con(n):
    return f"QUÁ HẠN {-n} ngày" if n < 0 else "hôm nay" if n == 0 else f"còn {n} ngày"


def nhac(so_, k, nay, r):
    """Danh sách nhắc, không kèm số tiền. Xếp: nguy hiểm; đã đến hạn; sắp đến hạn."""
    ds = []

    def them(loai, thu_tu, n, nd):
        ds.append((0 if loai == "NGUY HIỂM" else 1 if n <= 0 else 2, n if n > 0 else 0, thu_tu, n, f"{loai}: {nd}"))

    for d in so_["cong_trinh"]:
        if chuan_hoa(c(d, "an_toan_chat_luong")) == "nghiem_trong":
            them("NGUY HIỂM", 0, 0, ten_ct(d) + (f": {gon(c(d, 'mo_ta_an_toan'))}" if c(d, "mo_ta_an_toan") else " có vấn đề an toàn, chất lượng nghiêm trọng, sổ chưa ghi lỗi gì, ở đâu"))
    for d in so_["quyet_dinh"]:
        tt = chuan_hoa(c(d, "trang_thai"))
        if tt == "cho_quyet":
            h = r.ngay(d, "han_quyet", "Quyết định")
            if h is None:
                r.loi.append(f"Quyết định dòng {d['_hang']}: chưa có hạn quyết")
            elif (h - nay).days <= k["nhac_truoc_ngay"]:
                them("QUYẾT", 1, (h - nay).days, f"{gon(c(d, 'can_quyet'))} ({con((h - nay).days)})")
        elif tt == "da_quyet" and chuan_hoa(c(d, "da_xem_lai")) != "co":
            h = r.ngay(d, "ngay_xem_lai", "Quyết định")
            if h and h <= nay:
                them("XEM LẠI", 4, (h - nay).days, f"{gon(c(d, 'can_quyet'))} (đã quyết, đến ngày so với thực tế)")
    for d in so_["han"]:
        if chuan_hoa(c(d, "trang_thai")) == "xong":
            continue
        h = r.ngay(d, "ngay_het_han", "Hạn")
        if h is None:
            r.loi.append(f"Hạn dòng {d['_hang']}: chưa có ngày hết hạn")
            continue
        truoc = r.so(d, "phai_lam_truoc_ngay", "Hạn")
        lam = h - dt.timedelta(int(truoc or 0))
        n = (lam - nay).days
        if n <= k["nhac_truoc_han_hop_dong_ngay"]:
            noi = gon(" ".join(x for x in (c(d, "loai"), c(d, "noi_dung"), c(d, "cong_trinh")) if x))
            them("HẠN", 2, n, f"{noi}, " + (f"ĐÃ HẾT HẠN {h:%d/%m}" if h < nay else f"hết hạn {h:%d/%m} ({con(n)}), chưa ghi phải làm trước mấy ngày" if truoc is None else f"phải làm trước {lam:%d/%m} ({con(n)})"))
    for d in so_["viec_giao"]:
        if chuan_hoa(c(d, "trang_thai")) in ("xong", "dung"):
            continue
        h = r.ngay(d, "han", "Việc giao")
        if h is None:
            r.loi.append(f"Việc giao dòng {d['_hang']}: chưa có hạn")
            continue
        n, gh = (h - nay).days, r.so(d, "so_lan_gia_han", "Việc giao") or 0
        if n <= k["nhac_truoc_ngay"]:
            them("VIỆC", 3, n, f"{gon(c(d, 'noi_dung'))} - {c(d, 'nguoi_lam') or c(d, 'phong') or 'chưa có người'} ({con(n)}" + (f", đã gia hạn {gh:g} lần" if gh >= 2 else "") + ")")
    # Cùng nhóm đã đến hạn: việc chờ Giám đốc quyết đứng trước, rồi đến việc trễ lâu nhất.
    ds.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    return [x[4] for x in ds]


THU = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]


def tin_ngan(viec, ct, t, k, nay, loi):
    """Tin nhắc gửi Zalo: dưới 2.000 ký tự, không có số tiền."""
    m = int(k["so_viec_toi_da_moi_tin"])
    dau = f"{THU[nay.weekday()]} {nay:%d/%m}: " + (f"{len(viec)} việc cần xử lý" if viec else "không có việc đến hạn")
    o = [dau] + [f"{i}. {x}" for i, x in enumerate(viec[:m], 1)]
    if len(viec) > m:
        o.append(f"Còn {len(viec) - m} việc khác trong sổ.")
    o.append("")
    do, cu = [x["ten"] for x in ct if x["mau"] == "ĐỎ"], [x["ten"] for x in ct if x["cu"]]
    if do:
        o.append("Công trình đỏ: " + ", ".join(do))
    if t.get("than_trong") and t["than_trong"]["thieu"]:
        o.append(f"Tiền: có thể xuống dưới mức tối thiểu từ {t['than_trong']['thieu']:%d/%m}")
    if t["cu"] or not t["co"]:
        o.append("Số dư tiền chưa cập nhật.")
    if cu:
        o.append("Số liệu cũ: " + ", ".join(cu))
    if loi:
        o.append(f"Sổ có {len(loi)} ô ghi sai, cần sửa.")
    return "\n".join(o).strip()[:1990]


def phan_tich(so_, nay):
    r = Doc()
    k = cai_dat(so_["cai_dat"], r)
    ct = [cong_trinh(d, k, nay, r) for d in so_["cong_trinh"]]
    t = tien(so_["thu_chi"], k, nay, r)
    viec = nhac(so_, k, nay, r)
    loi = list(dict.fromkeys(r.loi))
    return k, ct, t, viec, loi, tin_ngan(viec, ct, t, k, nay, loi)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("so")
    p.add_argument("--ngay")
    p.add_argument("--thu-tre", type=int, default=14, help="số ngày trễ giả định của mọi khoản thu sắp tới")
    p.add_argument("--ket-luan", help="tệp .json các kết luận đã phân tích")
    p.add_argument("--ghi-vao", help="sổ .xlsx để ghi trang Kết luận vào")
    p.add_argument("-o", "--out", default="ban_tin.xlsx")
    a = p.parse_args()
    nay = ngay(a.ngay, "--ngay") if a.ngay else dt.date.today()
    if bool(a.ket_luan) != bool(a.ghi_vao):
        raise LoiDuLieu("--ket-luan và --ghi-vao phải đi cùng nhau")
    if a.ket_luan:
        wb = load_workbook(a.ghi_vao)
        so_kl = ghi_ket_luan(wb, a.ket_luan, nay)
        luu(wb, a.ghi_vao)
        print(f"Đã ghi {so_kl} kết luận vào trang {KET_LUAN} của {a.ghi_vao}\n")
    so_ = doc_so(a.so)
    k, ct, t, viec, loi, tin = phan_tich(so_, nay)
    r2 = Doc()
    them = tat_ca(so_, k, nay, r2, ct)
    loi += [x for x in dict.fromkeys(r2.loi) if x not in loi]
    dv = k.get("don_vi_tien") or "chưa ghi đơn vị"
    xep = {"ĐỎ": 0, "SỐ CŨ": 1, "VÀNG": 2, "CHƯA ĐỦ SỐ": 3, "CHƯA KHỞI CÔNG": 4, "XANH": 5}
    ct.sort(key=lambda x: (xep[x["mau"]], x["diem"] if x["diem"] is not None else 999))
    f = lambda v: "chưa có" if v is None else f"{v:,.0f}"
    print(f"BẢN TIN {nay:%d/%m/%Y} (tiền: {dv})")
    if any(str(v).startswith("MẪU") for t_ in TRANG[:5] + tuple(TRANG_THEM) for d in so_.get(t_, []) for v in d.values()):
        print("CẢNH BÁO: sổ còn dòng MẪU là số liệu ví dụ, không dùng để quyết định")
    for x in doc_ket_luan(so_, nay):
        print(x)
    print(f"\nVIỆC ĐẾN HẠN: {len(viec)}")
    for x in viec:
        print(" -", x)
    print("\nCÔNG TRÌNH")
    cho = [khoa_ten(c(d, "dong")) for d in so_.get("can_xac_nhan", [])]
    for x in ct:
        print(f" - {'CHỜ XÁC NHẬN, tạm tính XANH' if x['mau'] == 'XANH' and khoa_ten(x['ten']) in cho else x['mau']} {x['ten']}: điểm {'không chấm (dự án đầu tư)' if x['loai'] == 'dau_tu' else str(x['diem']) + (' (tính trên số cũ, không dùng để kết luận)' if x['cu'] else '') if x['diem'] is not None else 'chưa chấm' if x['mau'] == 'CHƯA KHỞI CÔNG' else 'chưa đủ số để chấm'}"
              + (f", lãi dự báo {f(x['lai'])} (kế hoạch {f(x['lai_kh'])})" if x["loai"] != "dau_tu" else "")
              + (f"; {'; '.join(x['do'] + x['vang'])}" if x["do"] or x["vang"] else "") + (f"; thiếu: {', '.join(x['thieu'])}" if x["thieu"] else "")
              + (f"; TẠM TÍNH, còn {cho.count(khoa_ten(x['ten']))} chỗ chờ xác nhận" if khoa_ten(x["ten"]) in cho else "") + (f"; ô cũ nhất chốt {x['chot']:%d/%m}" if x["chot"] else "") + f"; phụ trách {x['nguoi'] or 'CHƯA CÓ'}")
    print("\nTIỀN")
    if not t["co"]:
        print(" - Chưa có số dư ở trang Cài đặt, chưa kết luận được")
    else:
        muc = "MỨC TỐI THIỂU" if k["muc_tien_toi_thieu"] else "0"
        if not k["muc_tien_toi_thieu"]:
            print(" - Giám đốc chưa đặt mức tiền tối thiểu, đang chỉ so với 0")
        for ten, nhan in (("co_so", "Cơ sở, khoản thu sắp tới về đúng ngày, khoản đã quá hạn không tính"), ("than_trong", "Thận trọng, chỉ tính khoản thu chắc chắn")):
            y = t[ten]
            print(f" - {nhan}: thấp nhất {f(y['thap'])} ngày {y['ngay_thap']:%d/%m}; " + (f"DƯỚI {muc} từ {y['thieu']:%d/%m}" if y["thieu"] else f"không xuống dưới {muc.lower()}")
                  + (". Các ngày dưới mức: " + "; ".join(f"{n:%d/%m} còn {f(s)}" + (f" trước khi thu, cuối ngày {f(e)}" if e != s else "") for n, s, e in y["duoi"][:6]) if len(y["duoi"]) > 1 else ""))
        print(" - Trong một ngày, tính chi trước rồi mới tính thu")
        tre = dt.timedelta(a.thu_tre)
        cham = [{**d, "ngay": n + tre} if chuan_hoa(c(d, "thu_chi")) == "thu" and (n := Doc().ngay(d, "ngay", "")) and n >= nay else d for d in so_["thu_chi"]]
        y = tien(cham, k, nay, Doc())["than_trong"]
        print(f" - Thử nếu mọi khoản thu trễ thêm {a.thu_tre} ngày: thấp nhất {f(y['thap'])} ngày {y['ngay_thap']:%d/%m}")
        if t["cu"]:
            print(" - CHÚ Ý: số dư chốt " + (f"ngày {t['moc']:%d/%m}" if t["moc"] else "không rõ ngày") + ", đã cũ")
    for n, nd, st, ng in t["qua_thu"]:
        print(f" - Quá hạn chưa thu {(nay - n).days} ngày: {nd}, {f(st)}, {ng or 'chưa có người theo'}")
    for n, nd, st, ng in t["qua_chi"]:
        print(f" - Quá hạn chưa trả {(nay - n).days} ngày, đã tính như phải trả hôm nay: {nd}, {f(st)}, {ng or 'chưa có người theo'}")
    for ten, ds in them:
        print(f"\n{ten}")
        for can, x in ds:
            print(" - " + ("CHÚ Ý: " if can else "") + x)
    for x in loi:
        print("CẢNH BÁO:", x)
    print("\nTIN NHẮC NGẮN\n" + tin)

    wb = Workbook()
    ws = wb.active
    ws.title = "Công trình"
    tieu_de(ws, f"ĐÁNH GIÁ CÔNG TRÌNH ĐẾN {nay:%d/%m/%Y} ({dv})", 14)
    tc = ["Lãi dự báo", "Tiến độ", "Tiền", "An toàn, chất lượng", "Pháp lý", "Nguồn lực"]
    hang_tieu_de(ws, 3, ["Công trình", "Màu", "Điểm", "Kỳ trước", "Lãi dự báo (25)", "Tiến độ (20)", "Tiền (20)", "An toàn, chất lượng (15)", "Pháp lý (10)", "Nguồn lực (10)", "Lãi dự báo cuối", "Lãi kế hoạch", "Vấn đề, số còn thiếu", "Phụ trách"],
                 [26, 13, 9, 9, 11, 11, 11, 13, 10, 11, 16, 16, 52, 20])
    for i, x in enumerate(ct, 4):
        vd = "; ".join(x["do"] + x["vang"] + ([f"thiếu: {', '.join(x['thieu'])}"] if x["thieu"] else []))
        ghi_hang(ws, i, [an_toan(x["ten"]), x["mau"], f"=ROUND(SUM(E{i}:J{i}),0)" if x["diem"] is not None else "-", x["truoc"], *[x["chi_tiet"].get(m) if x["loai"] != "dau_tu" else None for m in tc], x["lai"], x["lai_kh"], an_toan(vd), an_toan(x["nguoi"])],
                 {**{j: "0.0" for j in range(5, 11)}, 11: "#,##0", 12: "#,##0"}, nen={"ĐỎ": NEN_CANH_BAO, "VÀNG": NEN_NHAP, "SỐ CŨ": NEN_NHOM}.get(x["mau"]))
    trang_in(ws)
    w2 = wb.create_sheet("Việc đến hạn")
    tieu_de(w2, "VIỆC ĐẾN HẠN", 2)
    hang_tieu_de(w2, 3, ["TT", "Nội dung"], [6, 110])
    for i, x in enumerate(viec, 1):
        ghi_hang(w2, i + 3, [i, an_toan(x)])
    for i, x in enumerate(loi, len(viec) + 5):
        ghi_hang(w2, i, ["", an_toan("Ô cần sửa: " + x)], nen=NEN_CANH_BAO)
    trang_in(w2)
    w3 = wb.create_sheet("Theo dõi thêm")
    tieu_de(w3, "CÔNG NỢ, PHÁT SINH, VIỆC SẮP TỚI, NHÂN SỰ, VẬT TƯ, CÁC PHÒNG", 2)
    hang_tieu_de(w3, 3, ["Phần", "Nội dung"], [32, 110])
    i = 4
    for ten, ds in them:
        for can, x in ds:
            ghi_hang(w3, i, [ten.capitalize(), an_toan(x)], nen=NEN_CANH_BAO if can else None)
            i += 1
    trang_in(w3)
    luu(wb, a.out)
    print(f"\nĐã ghi {a.out}")


if __name__ == "__main__":
    chay(main)
