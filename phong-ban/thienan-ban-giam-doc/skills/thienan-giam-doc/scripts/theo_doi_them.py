"""Sáu trang theo dõi thêm của sổ điều hành và trang Kết luận. ban_tin.py và gop_so.py dùng chung.

Các trang này không bắt buộc: sổ cũ chưa có vẫn chạy, gop_so.py tự thêm trang trống.
"""
import json

from xlsx_chung import NEN_CANH_BAO, LoiDuLieu, an_toan, chuan_hoa, ghi_hang, hang_tieu_de, ngay, trang_in

# khóa trang: (tên trang, [(tên cột, độ rộng, các lựa chọn)])
TRANG_THEM = {
    "cong_no": ("Công nợ", [("Khách nợ", 28, None), ("Công trình", 22, None), ("Nội dung", 34, None), ("Còn nợ", 14, None), ("Ngày đến hạn", 13, None), ("Ngày hẹn trả", 13, None),
                            ("Vướng mắc", 34, None), ("Người theo dõi", 20, None), ("Đã xong", 10, ("Có", "Không"))]),
    "phat_sinh": ("Phát sinh", [("Mã", 8, None), ("Công trình", 22, None), ("Nội dung", 38, None), ("Giá đề nghị", 14, None), ("Chi phí đã làm", 14, None), ("Đã làm", 10, ("Có", "Không")),
                                ("Trạng thái", 13, ("Chưa gửi", "Đã gửi", "Đã duyệt", "Từ chối")), ("Ngày gửi", 13, None), ("Người theo dõi", 20, None)]),
    "viec_sap_toi": ("Việc sắp tới", [("Gói việc", 34, None), ("Chủ đầu tư", 24, None), ("Giá trị", 14, None), ("Khả năng (%)", 12, None), ("Ngày nộp", 13, None),
                                      ("Trạng thái", 14, ("Đang xem", "Đã nộp", "Trúng", "Trượt", "Bỏ")), ("Người phụ trách", 20, None)]),
    "nhan_su_chu_chot": ("Nhân sự chủ chốt", [("Vị trí", 28, None), ("Nơi làm", 24, None), ("Người giữ", 22, None), ("Tình trạng", 14, ("Ổn", "Có thể nghỉ", "Đang trống")),
                                              ("Người thay", 16, ("Có", "Đang kèm", "Chưa có")), ("Việc cần làm", 36, None), ("Hạn", 13, None)]),
    "vat_tu_mua_sam": ("Vật tư, mua sắm", [("Công trình", 22, None), ("Nội dung", 30, None), ("Đơn vị", 9, None), ("Định mức", 13, None), ("Thực dùng", 13, None),
                                           ("Giá mua", 13, None), ("Giá so sánh", 13, None), ("Số báo giá", 10, None), ("Người phụ trách", 20, None)]),
    "chi_tieu_phong": ("Chỉ tiêu phòng", [("Phòng", 24, None), ("Chỉ tiêu", 34, None), ("Đơn vị", 12, None), ("Kế hoạch", 14, None), ("Thực hiện", 14, None), ("Chiều tốt", 10, ("Cao", "Thấp")),
                                          ("Vướng mắc", 36, None), ("Cần Giám đốc", 36, None), ("Người phụ trách", 20, None), ("Ngày chốt", 13, None)]),
}
MUC_THEM = {"no_qua_han_bao_dong_ngay": 60, "phat_sinh_cho_tra_loi_ngay": 14, "hao_hut_bao_dong": 5, "gia_mua_vuot_bao_dong": 5, "so_bao_gia_toi_thieu": 3, "san_luong_can_moi_thang": 0,
            "chi_tieu_lech_bao_dong": 10, "chi_tieu_cu_sau_ngay": 35}
KET_LUAN = "Kết luận"
COT_KL = ("Nhóm", "Kết luận", "Đề xuất", "Căn cứ", "Hạn", "Người làm")
NHOM_KL = ("An toàn", "Tiền", "Lãi lỗ", "Tiến độ", "Hợp đồng, pháp lý", "Việc sắp tới", "Con người", "Mua sắm, vật tư", "Công ty, các phòng", "Khác")


def chu(d, cot):
    return "" if d.get(cot) is None else str(d[cot]).strip()


def f(v):
    return f"{v:,.10g}" if abs(v) < 1000 else f"{v:,.0f}"


def cong_no(ds, k, nay, r):
    """Tuổi nợ theo ngày đến hạn. Không cộng vào dự báo tiền, vì khoản sắp thu đã ở trang Thu chi."""
    nhom, khach, o, tong = {}, {}, [], 0
    for d in ds:
        if chuan_hoa(chu(d, "da_xong")) == "co":
            continue
        no, han, hen = r.so(d, "con_no", "Công nợ"), r.ngay(d, "ngay_den_han", "Công nợ"), r.ngay(d, "ngay_hen_tra", "Công nợ")
        if no is None or not chu(d, "khach_no"):
            r.loi.append(f"Công nợ dòng {d['_hang']}: thiếu khách nợ hoặc số còn nợ")
            continue
        tre = (nay - han).days if han else None
        ten = "chưa ghi ngày đến hạn" if tre is None else "chưa đến hạn" if tre <= 0 else next(t for m, t in ((30, "quá 1-30 ngày"), (60, "quá 31-60 ngày"), (90, "quá 61-90 ngày"), (10**9, "quá trên 90 ngày")) if tre <= m)
        tong += no
        nhom[ten] = nhom.get(ten, 0) + no
        x = khach.setdefault(chuan_hoa(d["khach_no"]), {"ten": chu(d, "khach_no"), "no": 0, "qua": 0, "tre": 0, "hut": None, "nguoi": "", "vuong": ""})
        x["no"] += no
        if tre and tre > 0:
            x["qua"] += no
            if tre >= x["tre"]:
                x.update(tre=tre, nguoi=chu(d, "nguoi_theo_doi"), vuong=chu(d, "vuong_mac"))
        if hen and hen < nay:
            x["hut"] = max(x["hut"] or 0, (nay - hen).days)
    if not tong:
        return []
    thu_tu = ["chưa đến hạn", "quá 1-30 ngày", "quá 31-60 ngày", "quá 61-90 ngày", "quá trên 90 ngày", "chưa ghi ngày đến hạn"]
    o.append((False, f"Tổng còn phải thu {f(tong)}: " + "; ".join(f"{t} {f(nhom[t])}" for t in thu_tu if t in nhom)))
    for x in sorted(khach.values(), key=lambda x: (-x["tre"], -x["qua"])):
        if x["tre"] >= k["no_qua_han_bao_dong_ngay"] or x["hut"]:
            o.append((True, f"{x['ten']}: " + ("; ".join(filter(None, [f"quá hạn {f(x['qua'])}, lâu nhất {x['tre']} ngày" if x["tre"] else f"còn nợ {f(x['no'])}", f"đã lỡ hẹn trả {x['hut']} ngày" if x["hut"] else "", x["vuong"]])))
                      + f"; theo dõi: {x['nguoi'] or 'CHƯA CÓ NGƯỜI'}"))
    lon = max(khach.values(), key=lambda x: x["no"])
    if len(khach) > 1 and lon["no"] > 0.5 * tong:
        o.append((True, f"{lon['ten']} chiếm {100 * lon['no'] / tong:.0f}% nợ phải thu, phụ thuộc một khách"))
    return o


def phat_sinh(ds, k, nay, r, lai):
    """Việc đã làm mà chưa được duyệt là tiền đang bỏ ra không có gì bảo đảm."""
    o, theo_ct = [], {}
    for d in ds:
        tt, lam, ct = chuan_hoa(chu(d, "trang_thai")), chuan_hoa(chu(d, "da_lam")) == "co", chu(d, "cong_trinh") or "chưa ghi công trình"
        gia, chi, gui = r.so(d, "gia_de_nghi", "Phát sinh"), r.so(d, "chi_phi_da_lam", "Phát sinh"), r.ngay(d, "ngay_gui", "Phát sinh")
        if tt not in ("chua_gui", "da_gui", "da_duyet", "tu_choi"):
            r.loi.append(f"Phát sinh dòng {d['_hang']}: chưa chọn Trạng thái")
        if tt == "da_duyet":
            continue
        nd = f"{ct}, {chu(d, 'noi_dung')}"
        ai = f"; theo dõi: {chu(d, 'nguoi_theo_doi') or 'CHƯA CÓ NGƯỜI'}"
        if lam:
            x = theo_ct.setdefault(chuan_hoa(ct), [ct, 0.0, 0])
            x[1] += chi if chi is not None else gia or 0
            x[2] += chi is None
            o.append((True, f"ĐÃ LÀM, {'BỊ TỪ CHỐI' if tt == 'tu_choi' else 'CHƯA GỬI văn bản' if tt == 'chua_gui' else 'chưa được duyệt'}: {nd}" + (f", đề nghị {f(gia)}" if gia is not None else ", chưa tính giá") + ai))
        elif tt == "chua_gui":
            o.append((False, f"Chưa làm, chưa gửi: {nd}. Chưa có văn bản chấp thuận thì chưa làm" + ai))
        if tt == "da_gui":
            if gui is None:
                r.loi.append(f"Phát sinh dòng {d['_hang']}: đã gửi nhưng chưa ghi ngày gửi")
            elif (nay - gui).days >= k["phat_sinh_cho_tra_loi_ngay"]:
                o.append((True, f"Chờ trả lời {(nay - gui).days} ngày: {nd}" + ai))
    dau = []
    for key, (ct, tien, thieu) in theo_ct.items():
        x = lai.get(key)
        dau.append((True, f"{ct}: đã bỏ ra {f(tien)} cho phát sinh chưa được duyệt" + (f", bằng {100 * tien / x:.0f}% lãi dự báo" if x and x > 0 else ", công trình đang dự báo lỗ" if x is not None else "")
                    + (f" ({thieu} khoản chưa có chi phí, tạm lấy theo giá đề nghị)" if thieu else "")))
    return dau + o


def viec_sap_toi(ds, cong_trinh, k, nay, r):
    """Việc còn trong tay và gói đang theo. Không cộng gói chưa trúng vào việc chắc chắn."""
    from ban_tin import Doc
    con, thieu, im = 0.0, 0, Doc()
    for d in cong_trinh:
        if chuan_hoa(chu(d, "loai")) == "dau_tu":
            continue
        hd, tt = im.so(d, "gia_hop_dong", ""), im.so(d, "thuc_te", "", True)
        if hd is None or tt is None:
            thieu += 1
        else:
            con += hd * (1 - tt / 100)
    trung = theo = ky_vong = 0
    o, han = [], []
    for d in ds:
        tt, gt, kn, n = chuan_hoa(chu(d, "trang_thai")), r.so(d, "gia_tri", "Việc sắp tới"), r.so(d, "kha_nang", "Việc sắp tới", True), r.ngay(d, "ngay_nop", "Việc sắp tới")
        if tt == "trung":
            trung += gt or 0
        elif tt in ("dang_xem", "da_nop"):
            theo += gt or 0
            ky_vong += (gt or 0) * (kn or 0) / 100
            if kn is None:
                r.loi.append(f"Việc sắp tới dòng {d['_hang']}: chưa ghi khả năng trúng, đang tính là 0")
            if tt == "dang_xem" and n and (n - nay).days <= k["nhac_truoc_han_hop_dong_ngay"]:
                c = (n - nay).days
                han.append((True, f"{chu(d, 'goi_viec')}: " + (f"ĐÃ QUA ngày nộp {-c} ngày, cập nhật trạng thái" if c < 0 else f"nộp hồ sơ sau {c} ngày, còn đang xem") + f"; phụ trách: {chu(d, 'nguoi_phu_trach') or 'CHƯA CÓ'}"))
    if not ds and not con:
        return []
    chac, muc = con + trung, k["san_luong_can_moi_thang"]
    s = f"Việc chắc chắn còn {f(chac)}" + (f", trong đó mới trúng {f(trung)}" if trung else "") + (f"; {thieu} công trình thiếu số nên chưa tính" if thieu else "")
    if muc:
        s += f"; đủ khoảng {chac / muc:.1f} tháng với mức cần {f(muc)} mỗi tháng"
    o.append((bool(muc and chac / muc < 6), s + ("" if muc else ". Chưa đặt Sản lượng cần mỗi tháng nên chưa nói được đủ bao lâu")))
    if theo:
        o.append((False, f"Đang theo {f(theo)}, nhân khả năng trúng còn {f(ky_vong)}, chưa phải việc chắc chắn"))
    return o + han


def nhan_su(ds, k, nay, r):
    """Chỉ nêu tình trạng vị trí. Không đánh giá tính cách, không suy đoán."""
    o = []
    for d in ds:
        tt, thay, h = chuan_hoa(chu(d, "tinh_trang")), chuan_hoa(chu(d, "nguoi_thay")), r.ngay(d, "han", "Nhân sự chủ chốt")
        vt = ", ".join(x for x in (chu(d, "vi_tri"), chu(d, "noi_lam")) if x)
        y = {"dang_trong": "ĐANG TRỐNG", "co_the_nghi": "có thể nghỉ"}.get(tt, "")
        if tt not in ("on", "co_the_nghi", "dang_trong"):
            r.loi.append(f"Nhân sự chủ chốt dòng {d['_hang']}: chưa chọn Tình trạng")
        ly = [x for x in (y, "chưa có người thay" if thay == "chua_co" else "") if x]
        if ly:
            viec = chu(d, "viec_can_lam")
            o.append((bool(y), f"{vt}: {', '.join(ly)}; " + (viec if viec else "chưa có việc cần làm") + (f", hạn {h:%d/%m}" + (" ĐÃ QUÁ" if h < nay else "") if h else "")))
    return sorted(o, key=lambda x: not x[0])


def vat_tu(ds, k, nay, r):
    """Hao vượt định mức, giá mua vượt giá so sánh, thiếu báo giá. Là dấu hiệu để hỏi, không phải kết luận gian lận."""
    o, t = [], "Vật tư, mua sắm"
    for d in ds:
        dm, td, mua, ss, bg = (r.so(d, x, t) for x in ("dinh_muc", "thuc_dung", "gia_mua", "gia_so_sanh", "so_bao_gia"))
        ly = []
        if dm and td is not None and 100 * (td - dm) / dm > k["hao_hut_bao_dong"]:
            ly.append(f"dùng {f(td)} so định mức {f(dm)} {chu(d, 'don_vi')}, vượt {100 * (td - dm) / dm:.1f}%")
        if ss and mua is not None and 100 * (mua - ss) / ss > k["gia_mua_vuot_bao_dong"]:
            ly.append(f"mua {f(mua)}, cao hơn giá so sánh {100 * (mua - ss) / ss:.1f}%")
        if mua is not None and bg is not None and bg < k["so_bao_gia_toi_thieu"]:
            ly.append(f"chỉ có {bg:g} báo giá")
        if ly:
            o.append((True, f"{', '.join(x for x in (chu(d, 'cong_trinh'), chu(d, 'noi_dung')) if x)}: {'; '.join(ly)}; hỏi {chu(d, 'nguoi_phu_trach') or 'người phụ trách (chưa ghi)'}"))
    return o


def chi_tieu(ds, k, nay, r):
    """Mỗi phòng vài chỉ tiêu, kế hoạch và thực hiện cùng một kỳ. Dùng cho cả công ty và các phòng không có trang riêng."""
    o, phong, t = [], {}, "Chỉ tiêu phòng"
    for d in ds:
        # Lợi nhuận có thể âm, nên đọc theo cách của trang Cài đặt
        kh, th, n = r.so(d, "ke_hoach", "Cài đặt"), r.so(d, "thuc_hien", "Cài đặt"), r.ngay(d, "ngay_chot", t)
        p, dv, ly = chu(d, "phong") or "chưa ghi phòng", chu(d, "don_vi"), []
        x = phong.setdefault(chuan_hoa(p), [p, 0, 0])
        x[1] += 1
        so_ = f"{f(th)} so kế hoạch {f(kh)} {dv}".strip() if th is not None and kh is not None else ""
        if th is None:
            ly.append("chưa có số thực hiện")
        elif kh is None:
            ly.append(f"thực hiện {f(th)} {dv}, chưa có kế hoạch để so".replace(" ,", ","))
        elif chuan_hoa(chu(d, "chieu_tot")) == "thap":
            if th > kh:
                ly.append(so_ + ", vượt mức")
        elif chuan_hoa(chu(d, "chieu_tot")) != "cao":
            r.loi.append(f"{t} dòng {d['_hang']}: chưa chọn Chiều tốt (Cao hoặc Thấp)")
        elif th < 0 or kh - th > abs(kh) * k["chi_tieu_lech_bao_dong"] / 100:
            ly.append(so_ + ", thấp hơn kế hoạch")
        if n and (nay - n).days > k["chi_tieu_cu_sau_ngay"]:
            ly.append(f"số cũ, chốt {n:%d/%m}")
        if n is None:
            ly.append("chưa ghi ngày chốt")
        xin = chu(d, "can_giam_doc")
        if xin:
            ly.append(f"XIN GIÁM ĐỐC: {xin}")
        if ly:
            x[2] += 1
            o.append((True, f"{p}, {chu(d, 'chi_tieu')}: " + "; ".join(ly + ([chu(d, "vuong_mac")] if chu(d, "vuong_mac") else [])) + f"; phụ trách: {chu(d, 'nguoi_phu_trach') or 'CHƯA CÓ'}"))
    on = [p for p, _, xau in phong.values() if not xau]
    return o + ([(False, "Không có vấn đề: " + ", ".join(on))] if on else [])


def tat_ca(so_, k, nay, r, ct):
    """[(tiêu đề, [(cần chú ý?, câu)])]. Trang chưa có số liệu thì nói là chưa có, không nói là ổn."""
    lai = {chuan_hoa(x["ten"]): x["lai"] for x in ct}
    ds = [("CÔNG NỢ PHẢI THU", "cong_no", lambda d: cong_no(d, k, nay, r)), ("PHÁT SINH CHƯA ĐƯỢC DUYỆT", "phat_sinh", lambda d: phat_sinh(d, k, nay, r, lai)),
          ("VIỆC LÀM SẮP TỚI", "viec_sap_toi", lambda d: viec_sap_toi(d, so_["cong_trinh"], k, nay, r)), ("NHÂN SỰ CHỦ CHỐT", "nhan_su_chu_chot", lambda d: nhan_su(d, k, nay, r)),
          ("VẬT TƯ, MUA SẮM", "vat_tu_mua_sam", lambda d: vat_tu(d, k, nay, r)),
          ("CÔNG TY VÀ CÁC PHÒNG", "chi_tieu_phong", lambda d: chi_tieu(d, k, nay, r))]
    kq = []
    for ten, trang, ham in ds:
        d = so_.get(trang) or []
        o = ham(d) if d or trang == "viec_sap_toi" else []
        if not d:
            o.append((False, f"Trang {TRANG_THEM[trang][0]} chưa có số liệu, chưa kết luận được"))
        kq.append((ten, o or [(False, "Các dòng đang có chưa thấy vấn đề")]))
    return kq


def ghi_ket_luan(wb, tep, nay):
    """Ghi trang Kết luận vào sổ, để Duet báo cáo đúng điều đã phân tích."""
    with open(tep, encoding="utf-8-sig") as t:
        try:
            ds = json.load(t)
        except ValueError as e:
            raise LoiDuLieu(f"{tep}: không phải JSON hợp lệ ({e})") from e
    if not isinstance(ds, list) or not ds:
        raise LoiDuLieu(f"{tep}: cần một danh sách, mỗi mục có {', '.join(COT_KL)}")
    hang = []
    for i, d in enumerate(ds, 1):
        x = {chuan_hoa(a): b for a, b in d.items()}
        thieu = [c for c in COT_KL[:4] if not str(x.get(chuan_hoa(c)) or "").strip()]
        if thieu:
            raise LoiDuLieu(f"{tep}: kết luận {i} thiếu {', '.join(thieu)}")
        if x["nhom"] not in NHOM_KL:
            raise LoiDuLieu(f"{tep}: kết luận {i}, Nhóm phải là một trong: {'; '.join(NHOM_KL)}")
        hang.append([nay, *[an_toan(str(x.get(chuan_hoa(c)) or "")) if c != "Hạn" else ngay(x["han"], f"kết luận {i}, Hạn") if x.get("han") else None for c in COT_KL]])
    if KET_LUAN in wb.sheetnames:
        del wb[KET_LUAN]
    ws = wb.create_sheet(KET_LUAN, 1)
    hang_tieu_de(ws, 1, ["Ngày phân tích", *COT_KL], [14, 18, 50, 50, 44, 12, 22])
    for i, h in enumerate(hang, 2):
        ghi_hang(ws, i, h, {1: "dd/mm/yyyy", 6: "dd/mm/yyyy"}, nen=NEN_CANH_BAO if h[1] == "An toàn" else None)
    trang_in(ws)
    return len(hang)


def doc_ket_luan(so_, nay):
    """Các dòng in ra ở đầu bản tin. Kết luận là của ngày phân tích, không phải của hôm nay."""
    ds, o = so_.get("ket_luan") or [], []
    if not ds:
        return o
    try:
        n = ngay(ds[0].get("ngay_phan_tich"))
    except LoiDuLieu:
        n = None
    o.append(f"KẾT LUẬN CỦA LẦN PHÂN TÍCH {f'{n:%d/%m/%Y}' if n else 'không rõ ngày'}" + (f" (cách đây {(nay - n).days} ngày, đối chiếu lại với số bên dưới)" if n and (nay - n).days > 0 else ""))
    for d in ds:
        try:
            h = ngay(d.get("han")) if d.get("han") else None
        except LoiDuLieu:
            h = None
        o.append(f" - [{chu(d, 'nhom')}] {chu(d, 'ket_luan')} Đề xuất: {chu(d, 'de_xuat')}" + (f" Hạn {h:%d/%m}" + (" ĐÃ QUA." if h < nay else ".") if h else "") + (f" Người làm: {chu(d, 'nguoi_lam')}." if chu(d, "nguoi_lam") else "") + f" (căn cứ: {chu(d, 'can_cu')})")
    return o
