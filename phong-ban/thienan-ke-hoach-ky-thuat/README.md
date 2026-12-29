# Skill Phòng Kế hoạch Kỹ thuật

30 người, 15 chức danh. Mỗi vị trí có skill phụ trách, cộng một skill ghi góp ý.

| Vị trí | Skill | Công cụ Excel |
|---|---|---|
| Trưởng phòng Kế Hoạch Kỹ Thuật; Phó Trưởng phòng Kế Hoạch Kỹ Thuật; Phó phòng Kế hoạch Kỹ thuật | `thienan-truong-phong-khkt` | theo_doi_han, so_thay_doi |
| Kỹ sư kết cấu nhà xưởng | `thienan-ket-cau-nha-xuong` | boc_khoi_luong |
| Chuyên viên đấu thầu | `thienan-dau-thau` | theo_doi_han |
| Kỹ sư kinh tế xây dựng | `thienan-kinh-te-xay-dung` | tong_hop_du_toan, ra_soat_du_toan |
| Kỹ sư thanh quyết toán | `thienan-thanh-quyet-toan` | bang_thanh_toan, cham_thanh_toan, so_thay_doi |
| Kỹ sư QS | `thienan-qs` | boc_khoi_luong |
| Kỹ sư QS công trình | `thienan-qs-cong-trinh` | bang_thanh_toan, so_thay_doi |
| Kỹ sư QS M&E | `thienan-qs-me` | boc_khoi_luong, so_sanh_bao_gia |
| Chuyên viên Kế hoạch | `thienan-chuyen-vien-ke-hoach` | tien_do_cpm, nguon_luc |
| Trưởng bộ phận ME | `thienan-truong-bo-phan-me` | tien_do_cpm |
| Kỹ sư Thiết kế điện | `thienan-thiet-ke-dien` |  |
| Kỹ sư cấp thoát nước | `thienan-cap-thoat-nuoc` |  |
| Kỹ sư Thiết kế PCCC | `thienan-thiet-ke-pccc` |  |
| Cả phòng | `thienan-gop-y-ke-hoach-ky-thuat` | |

> Phần việc từng vị trí đang suy từ tên chức danh và thông lệ ngành. Người phụ trách phòng cần duyệt và điền `shared/quy-dinh-phong.md` trước khi dùng rộng. Căn cứ pháp lý rà ngày 29/12/2026, chưa đối chiếu bản ký số.

## Cài đặt

Ứng dụng Claude: **Plugin › Thêm › Thêm marketplace**, nhập `sondev01/thienan-ke-hoach-ky-thuat`.

Claude Code:

```
/plugin marketplace add sondev01/thienan-ke-hoach-ky-thuat
/plugin install thienan-ke-hoach-ky-thuat@thienan-ke-hoach-ky-thuat
```

## Skill tốt lên như thế nào

1. Nhân viên sửa câu trả lời, skill góp ý tạo ra một dòng chuẩn.
2. Người giữ sổ dán dòng đó vào `gop-y/so-gop-y.csv`.
3. Mỗi tuần chạy `python tools/tong_hop_gop_y.py` để gom các góp ý trùng nhau.
4. Người phụ trách duyệt hoặc từ chối, ghi vào cột `trang_thai`, `nguoi_duyet`.
5. Sửa skill hoặc `shared/quy-dinh-phong.md`, chạy lại `kiem-thu/tinh-huong.md`.
6. Tăng số phiên bản, ghi `CHANGELOG.md`, đẩy lên GitHub.

Skill không tự thay đổi khi chưa duyệt.

## Sửa repo

`shared/` là bản gốc. Sửa xong chạy:

```
python tools/dong_bo.py && python tools/kiem_tra.py && python -m unittest discover tests
```

Repo để riêng tư. Không đưa giá mua, tên người, số tài khoản lên đây.
