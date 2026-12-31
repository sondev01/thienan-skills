#!/usr/bin/env python3
"""Ghép số liệu các phòng gửi vào sổ điều hành, giữ nguồn từng ô, chỗ nghi ngờ thì để riêng chờ xác nhận.

python gop_so.py mau_so_dieu_hanh.xlsx mau_gop.json --ngay 2027-01-11 -o so_dieu_hanh_moi.xlsx
Tệp .json do Claude lập sau khi đọc tệp các phòng: {"phong_can_nop": [...], "dong": [{"trang", "phong", "nguon", "ngay_chot", "don_vi", "du_lieu": {tên cột: giá trị}}]}.
nguon ghi tệp, trang, dòng. Số tiền giữ nguyên như tệp gốc, ghi don_vi (đồng, nghìn đồng, triệu đồng, tỷ đồng), công cụ tự đổi. Ô không có số thì bỏ, không điền 0.
Tên viết tắt (CC, NX) tự hiểu là một; tên khác hẳn thì khai "ten_khac": {"tên trong tệp": "tên trong sổ"}. Nghi vấn trong ghi chú của phòng: thêm mục "hoi": [{"trang", "dong", "noi_dung", "nguon"}].
Hai phòng lệch nhau, nghi sai đơn vị, tên gần giống, phòng tự ghi đã quyết: không ghi vào sổ, đưa vào trang Cần xác nhận.
Mục chờ xác nhận của kỳ trước tự chuyển sang; đã rõ thì ghi "da_giai_quyet": ["đoạn chữ trong mục đó"].
Trang có thể ghép: Công trình, Thu chi, Việc giao, Hạn, Quyết định, Cài đặt, Công nợ, Phát sinh, Việc sắp tới, Nhân sự chủ chốt, "Vật tư, mua sắm", Chỉ tiêu phòng. Sổ cũ thiếu trang nào thì công cụ tự thêm.
Giám đốc xác nhận rồi thì thêm "xac_nhan": true vào dòng đúng, bỏ dòng sai, chạy lại. Sổ gốc không bị sửa.
"""
import argparse
import datetime as dt
import difflib
import json
from copy import copy

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from ban_tin import Doc, cai_dat, cong_trinh, doc_so, khoa_ten
from theo_doi_them import KET_LUAN, TRANG_THEM
from xlsx_chung import NEN_CANH_BAO, LoiDuLieu, an_toan, chay, chuan_hoa, ghi_hang, hang_tieu_de, luu, ngay, trang_in

KHOA = {"cong_trinh": ("cong_trinh",), "thu_chi": ("thu_chi", "noi_dung", "cong_trinh"), "viec_giao": ("noi_dung", "nguoi_lam"),
        "han": ("loai", "noi_dung", "cong_trinh"), "quyet_dinh": ("can_quyet",), "cai_dat": ("muc",),
        "cong_no": ("khach_no", "cong_trinh", "noi_dung"), "phat_sinh": ("cong_trinh", "noi_dung"), "viec_sap_toi": ("goi_viec",), "nhan_su_chu_chot": ("vi_tri", "noi_lam"), "vat_tu_mua_sam": ("cong_trinh", "noi_dung"),
        "chi_tieu_phong": ("phong", "chi_tieu")}
NHAN = {"cong_trinh": "cong_trinh", "cai_dat": "muc", "quyet_dinh": "can_quyet", "viec_sap_toi": "goi_viec", "nhan_su_chu_chot": "vi_tri", "chi_tieu_phong": "chi_tieu"}
BAT_BUOC = {"cong_trinh": ("cong_trinh",), "thu_chi": ("ngay", "thu_chi", "noi_dung", "so_tien"), "viec_giao": ("noi_dung", "han"),
            "han": ("noi_dung", "ngay_het_han"), "quyet_dinh": ("can_quyet",), "cai_dat": ("muc", "gia_tri"),
            "cong_no": ("khach_no", "con_no"), "phat_sinh": ("cong_trinh", "noi_dung"), "viec_sap_toi": ("goi_viec",), "nhan_su_chu_chot": ("vi_tri",), "vat_tu_mua_sam": ("noi_dung",), "chi_tieu_phong": ("phong", "chi_tieu")}
TIEN = {"cong_trinh": ("gia_hop_dong", "gia_von_ke_hoach", "chi_phi_da_chi", "uoc_chi_con_lai", "da_nghiem_thu", "da_thu"), "thu_chi": ("so_tien",),
        "cong_no": ("con_no",), "phat_sinh": ("gia_de_nghi", "chi_phi_da_lam"), "viec_sap_toi": ("gia_tri",)}
SO = {"viec_giao": ("so_lan_gia_han",), "han": ("phai_lam_truoc_ngay",), "vat_tu_mua_sam": ("dinh_muc", "thuc_dung", "gia_mua", "gia_so_sanh", "so_bao_gia"), "chi_tieu_phong": ("ke_hoach", "thuc_hien")}
PCT = ("ke_hoach", "thuc_te")
NGAY = {"cong_trinh": ("ngay_chot",), "thu_chi": ("ngay",), "viec_giao": ("han",), "han": ("ngay_het_han",), "quyet_dinh": ("han_quyet", "ngay_quyet", "ngay_xem_lai"),
        "cong_no": ("ngay_den_han", "ngay_hen_tra"), "phat_sinh": ("ngay_gui",), "viec_sap_toi": ("ngay_nop",), "nhan_su_chu_chot": ("han",), "chi_tieu_phong": ("ngay_chot",)}
CHON = {("cong_trinh", "loai"): ("Nhận thầu", "Đầu tư"), ("cong_trinh", "an_toan_chat_luong"): ("Tốt", "Cần xử lý", "Nghiêm trọng"),
        ("cong_trinh", "phap_ly"): ("Đủ", "Đang chờ", "Thiếu"), ("cong_trinh", "nguon_luc"): ("Đủ", "Căng", "Thiếu"),
        ("thu_chi", "thu_chi"): ("Thu", "Chi"), ("thu_chi", "chac_chan"): ("Có", "Không"), ("thu_chi", "da_xong"): ("Có", "Không"),
        **{(t, chuan_hoa(c)): lc for t, (_, cot) in TRANG_THEM.items() for c, _, lc in cot if lc}}
DON_VI = {"dong": 1, "vnd": 1, "nghin_dong": 1e3, "trieu_dong": 1e6, "trieu": 1e6, "ty_dong": 1e9, "ty": 1e9}
CUA_GIAM_DOC = ("trang_thai", "ket_qua_ly_do", "ngay_quyet", "ngay_xem_lai", "da_xem_lai")
MA = {"viec_giao": "V", "han": "H", "quyet_dinh": "Q", "phat_sinh": "P"}
NGUON, CHO = "Nguồn số liệu", "Cần xác nhận"


def khoa_o(cot, v):
    return khoa_ten(v) if cot == "cong_trinh" else chuan_hoa(v)


def giong(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) < 0.005 * max(1, abs(a))
    if isinstance(a, dt.datetime):
        a = a.date()
    if isinstance(b, dt.datetime):
        b = b.date()
    return chuan_hoa(a) == chuan_hoa(b)


def them_trang(wb):
    """Sổ bản cũ chưa có các trang theo dõi thêm: thêm trang trống có sẵn tiêu đề và danh sách chọn."""
    co, moi = {chuan_hoa(w.title) for w in wb}, []
    for t, (ten, cot) in TRANG_THEM.items():
        if t in co:
            continue
        w = wb.create_sheet(ten)
        hang_tieu_de(w, 1, [c for c, _, _ in cot], [r for _, r, _ in cot])
        w.freeze_panes = "A2"
        for j, (_, _, lc) in enumerate(cot, 1):
            if lc:
                x = DataValidation(type="list", formula1='"' + ",".join(lc) + '"', allow_blank=True)
                w.add_data_validation(x)
                x.add(f"{get_column_letter(j)}2:{get_column_letter(j)}200")
        moi.append(ten)
    return moi


class So:
    """Sổ đang mở: tìm dòng theo khóa, ghi ô, nhớ nguồn và ngày chốt từng ô."""

    def __init__(self, f):
        self.wb = load_workbook(f)
        self.trang_moi = them_trang(self.wb)
        self.ket_luan_cu = [[str(x or "") for x in r[1:4]] for r in self.wb[KET_LUAN].iter_rows(min_row=2, values_only=True) if any(r)] if KET_LUAN in self.wb.sheetnames else []
        if KET_LUAN in self.wb.sheetnames:  # kết luận của kỳ trước không được lẫn vào số của kỳ này
            del self.wb[KET_LUAN]
        self.ws = {chuan_hoa(w.title): w for w in self.wb}
        thieu = [t for t in KHOA if t not in self.ws]
        if thieu:
            raise LoiDuLieu(f"{f}: thiếu trang {', '.join(thieu)}. Dùng mẫu assets/mau_so_dieu_hanh.xlsx")
        self.cot = {t: {chuan_hoa(o.value): o.column for o in self.ws[t][1] if o.value} for t in KHOA}
        if "mo_ta_an_toan" not in self.cot["cong_trinh"]:  # sổ bản cũ chưa có cột này
            w = self.ws["cong_trinh"]
            j = max(self.cot["cong_trinh"].values()) + 1
            w.cell(1, j, "Mô tả an toàn")._style = copy(w.cell(1, j - 1)._style)
            self.cot["cong_trinh"]["mo_ta_an_toan"] = j
        self.nguon, self.co_mau, self.xoa_vd = {}, False, False
        self.bo_mau()
        w = self.ws.get(chuan_hoa(CHO))
        self.cho_cu = [tuple(str(x or "") for x in r) for r in w.iter_rows(min_row=2, max_col=4, values_only=True) if any(r)] if w else []
        self.dong_cu = {(t, h) for t in KHOA for h in self.dong(t)}
        if not self.co_mau:
            self.diem_cu(f)
        w = self.ws.get(chuan_hoa(NGUON))
        if w:
            for r in w.iter_rows(min_row=2, max_col=7, values_only=True):
                if r[0]:
                    self.nguon[(chuan_hoa(r[0]), r[1], chuan_hoa(r[2]))] = (r[2], r[3], r[4], r[5], ngay(r[6]) if r[6] else None)
        self.dv = DON_VI.get(chuan_hoa(self.lay("cai_dat", self.tim("cai_dat", ("don_vi_tien",)), "gia_tri")))
        if not self.dv:
            raise LoiDuLieu("Trang Cài đặt: mục Đơn vị tiền phải là đồng, nghìn đồng, triệu đồng hoặc tỷ đồng")

    def diem_cu(self, f):
        """Ghi điểm của sổ kỳ trước vào cột Điểm kỳ trước, tính tại ngày chốt của kỳ đó."""
        cu, r = doc_so(f), Doc()
        k = cai_dat(cu["cai_dat"], r)
        for d in cu["cong_trinh"]:
            n = Doc().ngay(d, "ngay_chot", "")
            diem = cong_trinh(d, k, n, r)["diem"] if n else None
            if diem is not None:
                self.ws["cong_trinh"].cell(d["_hang"], self.cot["cong_trinh"]["diem_ky_truoc"]).value = diem

    def bo_mau(self):
        for t in KHOA:
            w = self.ws[t]
            for i in range(2, w.max_row + 1):
                if any(str(o.value or "").startswith("MẪU") for o in w[i]):
                    self.co_mau = True
                    for o in w[i]:
                        o.value = None
        if self.co_mau:  # sổ mẫu: số dư, mức tối thiểu cũng chỉ là ví dụ
            for m, vd in (("so_du_tien", 12000), ("ngay_chot_so_du", dt.date(2027, 1, 11)), ("muc_tien_toi_thieu", 5000)):
                h = self.tim("cai_dat", (m,))
                if h and giong(self.lay("cai_dat", h, "gia_tri") or 0, vd):
                    self.xoa_vd = True
                    self.ws["cai_dat"].cell(h, self.cot["cai_dat"]["gia_tri"]).value = None

    def lay(self, t, h, cot):
        return self.ws[t].cell(h, self.cot[t][cot]).value if h and cot in self.cot[t] else None

    def dong(self, t):
        return [h for h in range(2, self.ws[t].max_row + 1) if any(o.value not in (None, "") for o in self.ws[t][h])]

    def khoa(self, t, h):
        return tuple(khoa_o(x, self.lay(t, h, x)) for x in KHOA[t])

    def tim(self, t, khoa):
        return next((h for h in self.dong(t) if self.khoa(t, h) == khoa), None)

    def moi(self, t):
        h = max(self.dong(t), default=1) + 1
        if t in MA:
            so = [int(x[1:]) for i in self.dong(t) if (x := str(self.lay(t, i, "ma") or ""))[1:].isdigit()]
            self.ws[t].cell(h, self.cot[t]["ma"]).value = f"{MA[t]}{max(so, default=0) + 1:02d}"
        return h

    def ghi(self, t, h, cot, v, d, chot):
        o = self.ws[t].cell(h, self.cot[t][cot])
        o.value = an_toan(v)
        if isinstance(v, str) and o.data_type == "f":
            o.data_type = "s"
        if isinstance(v, dt.date):
            o.number_format = "dd/mm/yyyy"
        ten = self.ws[t].cell(1, self.cot[t][cot]).value
        self.nguon[(t, "|".join(self.khoa(t, h)), cot)] = (ten, v, d.get("phong") or "", d.get("nguon") or "", chot)


def doi(t, d, so_, r):
    """Kiểm và đổi giá trị một dòng. Trả về (dữ liệu, lý do phải chờ xác nhận)."""
    kq, ly = {}, []
    for ten, v in (d.get("du_lieu") or {}).items():
        x = chuan_hoa(ten)
        if v is None or str(v).strip() == "":
            continue
        if x not in so_.cot[t]:
            ly.append(f"cột '{ten}' không có trong sổ")
            continue
        n = len(r.loi)
        o = {"_hang": 0, x: v}
        la_tien = x in TIEN.get(t, ()) or t == "cai_dat" and x == "gia_tri" and chuan_hoa(d["du_lieu"].get("Mục")) in ("so_du_tien", "muc_tien_toi_thieu")
        if la_tien:
            dv = DON_VI.get(chuan_hoa(d.get("don_vi")))
            if not dv:
                ly.append(f"{ten}: chưa rõ đơn vị tiền")
                continue
            v = r.so(o, x, "")
            if v is not None and t == "cai_dat" and d.get("tru") not in (None, ""):
                tru = r.so({"_hang": 0, "tru": d["tru"]}, "tru", "")
                v = None if tru is None else v - tru
            v = None if v is None else round(v * dv / so_.dv, 6)
        elif t == "cong_trinh" and x in PCT or t == "viec_sap_toi" and x == "kha_nang":
            v = r.so(o, x, "", True)
        elif x in SO.get(t, ()):
            v = r.so(o, x, "Cài đặt" if t == "chi_tieu_phong" else "")  # lợi nhuận có thể âm
        elif x in NGAY.get(t, ()):
            v = r.ngay(o, x, "")
        elif t == "cai_dat" and x == "gia_tri" and chuan_hoa(d["du_lieu"].get("Mục")) != "don_vi_tien":
            v = r.so(o, x, "")
        elif (t, x) in CHON:
            v = next((y for y in CHON[t, x] if chuan_hoa(y) == chuan_hoa(v)), None)
            if v is None:
                ly.append(f"{ten}: '{d['du_lieu'][ten]}' không thuộc các lựa chọn {', '.join(CHON[t, x])}")
        if len(r.loi) > n:
            ly += [f"{ten}: {e.split(': ', 1)[-1]}" for e in r.loi[n:]]
            if v == 1 and x in PCT:  # 1% là số hợp lệ, chỉ hỏi lại
                v = None
        if v is not None:
            kq[x] = v
    return kq, ly


def gop(so_, goc, nay):
    """Trả về (đã ghi, chờ xác nhận, ghi chú)."""
    r, da, cho, chu_y, lan_nay, truoc, da_ok = Doc(), [], [], [], {}, {}, set()
    ten_khac = {khoa_ten(a): b for a, b in (goc.get("ten_khac") or {}).items()}
    for x in goc.get("hoi") or []:
        cho.append((x.get("trang") or "", x.get("dong") or "", x.get("noi_dung") or "", x.get("nguon") or ""))
    for d in goc.get("dong") or []:
        t, ok = chuan_hoa(d.get("trang")), d.get("xac_nhan") is True
        noi = f"{d.get('phong') or 'chưa rõ phòng'}, {d.get('nguon') or 'chưa ghi nguồn'}"

        def giu(ly, nd=""):
            cho.append((d.get("trang") or "", nd, ly, noi))

        if t not in KHOA:
            giu("trang không có trong sổ")
            continue
        if not d.get("nguon"):
            giu("chưa ghi nguồn")
            continue
        try:
            chot = ngay(d["ngay_chot"]) if d.get("ngay_chot") else None
        except LoiDuLieu:
            chot = None
        if chot is None or chot > nay:
            giu("ngày chốt ở tương lai" if chot else "chưa rõ ngày chốt số liệu", str((d.get("du_lieu") or {}).get("Công trình") or ""))
            continue
        v, ly = doi(t, d, so_, r)
        if v.get("cong_trinh"):
            goc_ten = v["cong_trinh"]
            v["cong_trinh"] = ten_khac.get(khoa_ten(goc_ten), goc_ten)
            i = so_.tim("cong_trinh", (khoa_ten(v["cong_trinh"]),))
            if i:
                v["cong_trinh"] = so_.lay("cong_trinh", i, "cong_trinh")
            if chuan_hoa(goc_ten) != chuan_hoa(v["cong_trinh"]) and (x := f"Hiểu '{goc_ten}' là '{v['cong_trinh']}'") not in chu_y:
                chu_y.append(x)
        ten = " / ".join(str(v[x]) for x in KHOA[t] if x in v)
        for x in ly:
            giu(x, ten)
        if t == "cai_dat" and not ok and chuan_hoa(v.get("muc") or (d.get("du_lieu") or {}).get("Mục")) != "so_du_tien":
            giu("chỉ Giám đốc sửa trang Cài đặt, trừ số dư tiền", ten)
            continue
        khoa = tuple(khoa_o(x, v.get(x)) for x in KHOA[t])
        h = so_.tim(t, khoa)
        thieu = [x for x in BAT_BUOC[t] if x not in v]
        if thieu and (h is None or any(x in KHOA[t] for x in thieu)):
            giu("thiếu " + ", ".join(thieu), ten)
            continue
        if t == "quyet_dinh":
            cam = [x for x in CUA_GIAM_DOC if x in v and not (x == "trang_thai" and chuan_hoa(v[x]) == "cho_quyet")]
            if cam and not ok:
                giu("phòng tự ghi kết quả quyết định, chỉ Giám đốc xác nhận", ten)
                for x in cam:
                    del v[x]
            if h is None:
                v.setdefault("trang_thai", "Chờ quyết")
        if h is None and not ok and t == "thu_chi":
            trung = [i for i in so_.dong(t) if (t, i) in so_.dong_cu and chuan_hoa(so_.lay(t, i, "da_xong")) != "co" and chuan_hoa(so_.lay(t, i, "thu_chi")) == khoa[0]
                     and khoa_ten(so_.lay(t, i, "cong_trinh")) == khoa[2] and giong(so_.lay(t, i, "so_tien"), v["so_tien"])]
            if trung:
                giu(f"cùng công trình, cùng số tiền với khoản '{so_.lay(t, trung[0], 'noi_dung')}' đã có, dễ tính hai lần; là một thì dùng đúng tên cũ", ten)
                continue
        if h is None and not ok:
            gan = [so_.lay(t, i, NHAN.get(t, "noi_dung"))
                   for i in so_.dong(t) if difflib.SequenceMatcher(None, "|".join(so_.khoa(t, i)), "|".join(khoa)).ratio() >= 0.8
                   or t == "cong_trinh" and (khoa[0] in so_.khoa(t, i)[0] or so_.khoa(t, i)[0] in khoa[0])]
            so_khac = [i for i in gan if [x for x in chuan_hoa(i).split("_") if x.isdigit()] != [x for x in "_".join(khoa).split("_") if x.isdigit()]]
            if gan and (t == "cong_trinh" or len(so_khac) < len(gan)):
                nguy = "NGUY HIỂM, dòng này báo an toàn nghiêm trọng, xử lý ngay; " if chuan_hoa(v.get("an_toan_chat_luong")) == "nghiem_trong" else ""
                giu(f"{nguy}tên gần giống '{gan[0]}' đã có trong sổ, cùng một hay khác nhau?", ten)
                continue
        if t not in ("cong_trinh", "cai_dat") and v.get("cong_trinh"):
            ds = [so_.khoa("cong_trinh", i)[0] for i in so_.dong("cong_trinh")]
            if ds and khoa_ten(v["cong_trinh"]) not in ds:
                chu_y.append(f"{ten}: công trình '{v['cong_trinh']}' chưa có ở trang Công trình")
        if h is None:
            h = so_.moi(t)
            for x in KHOA[t]:
                if x in v:
                    so_.ws[t].cell(h, so_.cot[t][x]).value = an_toan(v[x])
            chu_y.append(f"Dòng mới ở trang {so_.ws[t].title}: {ten}")
        ghi_khoa = "|".join(so_.khoa(t, h))
        for x, moi in v.items():
            if x == "ngay_chot":
                continue
            cu, k = so_.lay(t, h, x), (t, ghi_khoa, x)
            ten_cot = so_.ws[t].cell(1, so_.cot[t][x]).value
            luc = (so_.nguon.get(k) or (None,) * 5)[4] or (ngay(so_.lay(t, h, "ngay_chot")) if t == "cong_trinh" and so_.lay(t, h, "ngay_chot") else None)
            if x in KHOA[t]:
                if k not in so_.nguon:
                    so_.ghi(t, h, x, moi, d, chot)
                continue
            if k in da_ok and not ok or k in lan_nay and giong(cu, moi):
                continue
            if k in lan_nay and not ok and not giong(truoc[k][2], moi):  # hai nguồn lệch: trả ô về như cũ, không chọn hộ
                giu(f"{ten_cot} lệch: {hien(moi)} ({chot:%d/%m}) với {hien(truoc[k][2])} của {lan_nay[k]}", ten)
                so_.ws[t].cell(h, so_.cot[t][x]).value = truoc[k][0]
                so_.nguon.pop(k, None)
                if truoc[k][1]:
                    so_.nguon[k] = truoc[k][1]
                da[:] = [y for y in da if y[:3] != (so_.ws[t].title, ten, ten_cot)]
                continue
            if cu not in (None, "") and not giong(cu, moi) and not ok:
                if luc and chot < luc:
                    giu(f"{ten_cot}: số gửi ({hien(moi)}, chốt {chot:%d/%m}) cũ hơn số trong sổ ({hien(cu)}, chốt {luc:%d/%m})", ten)
                    continue
                if x in TIEN.get(t, ()) and cu and moi and not 0.02 < moi / cu < 50:
                    giu(f"{ten_cot}: {hien(moi)} so với {hien(cu)} trong sổ, nghi sai đơn vị tiền", ten)
                    continue
                if x == "gia_hop_dong":
                    chu_y.append(f"{ten}: giá hợp đồng đổi từ {hien(cu)} thành {hien(moi)}, cần phụ lục")
                if t == "cong_trinh" and x in ("thuc_te", "chi_phi_da_chi", "da_nghiem_thu", "da_thu") and moi < cu:
                    chu_y.append(f"{ten}: {ten_cot} giảm từ {hien(cu)} còn {hien(moi)}, hỏi lại phòng gửi")
            if k not in lan_nay:
                truoc[k] = (cu, so_.nguon.get(k), moi)
            if ok:
                da_ok.add(k)
            if x == "an_toan_chat_luong" and cu not in (None, "") and not giong(cu, moi) and "mo_ta_an_toan" not in v:
                so_.ws[t].cell(h, so_.cot[t]["mo_ta_an_toan"]).value = None  # mức đã đổi thì mô tả cũ không còn đúng
            so_.ghi(t, h, x, moi, d, chot)
            lan_nay[k] = f"{noi} ({chot:%d/%m})"
            da.append((so_.ws[t].title, ten, ten_cot, cu, moi))
        if v.get("an_toan_chat_luong") == "Nghiêm trọng" and not so_.lay(t, h, "mo_ta_an_toan"):
            chu_y.append(f"{ten}: Nghiêm trọng nhưng chưa có Mô tả an toàn, hỏi ngay lỗi gì, ở đâu")
        if v.get("an_toan_chat_luong") == "Nghiêm trọng" and not any("dung" in so_.khoa("quyet_dinh", i)[0].split("_") for i in so_.dong("quyet_dinh")) and not any(chuan_hoa(z.get("trang")) == "quyet_dinh" for z in goc["dong"]):
            chu_y.append(f"{ten}: Nghiêm trọng nhưng chưa có dòng Quyết định 'Dừng thi công [vị trí] vì [lý do]'")
        if t == "cai_dat" and khoa == ("so_du_tien",):
            i = so_.tim("cai_dat", ("ngay_chot_so_du",))
            if i and v.get("gia_tri") is not None and giong(so_.lay(t, h, "gia_tri"), v["gia_tri"]):
                so_.ghi(t, i, "gia_tri", chot, d, chot)
    for h in so_.dong("cong_trinh"):  # ngày chốt của dòng = số cũ nhất trong các ô số, để số cũ không được coi là mới
        ten, cu = "|".join(so_.khoa("cong_trinh", h)), so_.lay("cong_trinh", h, "ngay_chot")
        ngay_o = []
        for x in TIEN["cong_trinh"][2:] + PCT + ("an_toan_chat_luong", "phap_ly", "nguon_luc"):
            if so_.lay("cong_trinh", h, x) not in (None, ""):
                n = so_.nguon.get(("cong_trinh", ten, x))
                ngay_o.append(n[4] if n and n[4] else ngay(cu) if cu else None)
        co = [x for x in ngay_o if x]
        if co and any(k[:2] == ("cong_trinh", ten) for k in lan_nay):
            o = so_.ws["cong_trinh"].cell(h, so_.cot["cong_trinh"]["ngay_chot"])
            o.value, o.number_format = min(co), "dd/mm/yyyy"
    xong = [chuan_hoa(x) for x in goc.get("da_giai_quyet") or []]
    for t, x, ly, ng in so_.cho_cu:  # mục kỳ trước giữ lại cho đến khi có số mới hoặc được báo đã giải quyết
        ly = ly.removeprefix("Kỳ trước: ")
        het = any(chuan_hoa(a) == chuan_hoa(t) and khoa_ten(b.split(" / ")[0]) == khoa_ten(x.split(" / ")[0]) and ly.startswith(cot) for a, b, cot, _, _ in da)
        if not het and not any(y and y in chuan_hoa(f"{x} {ly}") for y in xong) and not any(ly == z[2] and x == z[1] for z in cho):
            cho.append((t, x, "Kỳ trước: " + ly, ng))
    cho.sort(key=lambda x: "NGUY HIỂM" not in x[2])
    return da, cho, chu_y


def hien(v):
    if isinstance(v, (dt.date, dt.datetime)):
        return f"{v:%d/%m/%Y}"
    return f"{v:,.10g}" if isinstance(v, (int, float)) else str(v if v not in (None, "") else "trống")


def ghi_trang_phu(so_, cho):
    for ten in (NGUON, CHO):
        if ten in so_.wb.sheetnames:
            del so_.wb[ten]
    w = so_.wb.create_sheet(CHO)
    hang_tieu_de(w, 1, ["Trang", "Dòng", "Cần xác nhận", "Nguồn"], [16, 34, 70, 50])
    for i, x in enumerate(cho, 2):
        ghi_hang(w, i, [an_toan(str(y)) for y in x], nen=NEN_CANH_BAO)
    trang_in(w)
    w = so_.wb.create_sheet(NGUON)
    hang_tieu_de(w, 1, ["Trang", "Khóa dòng", "Cột", "Giá trị", "Phòng", "Nguồn", "Ngày chốt"], [16, 34, 20, 18, 22, 50, 13])
    for i, ((t, k, _), (cot, v, phong, ng, chot)) in enumerate(sorted(so_.nguon.items()), 2):
        ghi_hang(w, i, [so_.ws[t].title, an_toan(k), cot, an_toan(v), an_toan(phong), an_toan(ng), chot], {7: "dd/mm/yyyy", 4: "dd/mm/yyyy" if isinstance(v, (dt.date, dt.datetime)) else "#,##0.##"})
    trang_in(w)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("so")
    p.add_argument("gop")
    p.add_argument("--ngay")
    p.add_argument("-o", "--out", default="so_dieu_hanh_moi.xlsx")
    a = p.parse_args()
    nay = ngay(a.ngay, "--ngay") if a.ngay else dt.date.today()
    with open(a.gop, encoding="utf-8-sig") as f:
        try:
            goc = json.load(f)
        except ValueError as e:
            raise LoiDuLieu(f"{a.gop}: không phải JSON hợp lệ ({e})") from e
    if not isinstance(goc, dict) or not goc.get("dong"):
        raise LoiDuLieu(f"{a.gop}: chưa có dòng nào trong mục dong")
    so_ = So(a.so)
    da, cho, chu_y = gop(so_, goc, nay)
    ghi_trang_phu(so_, cho)
    luu(so_.wb, a.out)
    co = {chuan_hoa(d.get("phong")) for d in goc["dong"]}
    thieu = [x for x in goc.get("phong_can_nop") or [] if chuan_hoa(x) not in co]
    print(f"ĐÃ GHÉP {len(da)} ô, CẦN XÁC NHẬN {len(cho)} chỗ, tệp {a.out}")
    if so_.co_mau:
        print("Đã bỏ các dòng MẪU." + (" Số ví dụ ở trang Cài đặt cũng bỏ, Giám đốc cần cho mức tiền tối thiểu." if so_.xoa_vd else ""))
    doi_lai = {}
    for t, x, ct, cu, m in da:
        if t == "Công trình" and ct in ("Giá hợp đồng", "Chi phí đã chi", "Ước chi còn lại") and cu not in (None, "") and not giong(cu, m):
            doi_lai.setdefault(x, []).append((ct, (m - cu) * (1 if ct == "Giá hợp đồng" else -1)))
    for x, ds in doi_lai.items():
        print(f"LÃI DỰ BÁO {x} đổi {sum(v for _, v in ds):+,.10g} so với kỳ trước, gồm: " + "; ".join(f"do {ct} {v:+,.10g}" for ct, v in ds))
    if so_.trang_moi:
        print("Sổ bản cũ, đã thêm trang trống:", "; ".join(so_.trang_moi))
    if so_.ket_luan_cu:
        print("KẾT LUẬN KỲ TRƯỚC, đối chiếu xem đã làm chưa:")
        for nhom, kl, dx in so_.ket_luan_cu:
            print(f" - [{nhom}] {kl} Đề xuất: {dx}")
    if thieu:
        print("CHƯA NỘP:", ", ".join(thieu))
    for nd, ds in (("CẦN XÁC NHẬN (chưa ghi vào sổ)", [f"{t} | {x or 'chưa rõ dòng'}: {ly} [{ng}]" for t, x, ly, ng in cho]), ("CHÚ Ý", chu_y),
                   ("THAY ĐỔI", [f"{t} | {x}, {ct}: {hien(cu)} -> {hien(m)}" for t, x, ct, cu, m in da if cu not in (None, "") and not giong(cu, m)])):
        if ds:
            print(f"\n{nd}")
            for x in ds:
                print(" -", x)


if __name__ == "__main__":
    chay(main)
