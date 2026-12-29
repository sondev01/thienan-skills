# Skill Ban Điều hành Dự án Hạ tầng giao thông

37 người, 12 chức danh. Mỗi vị trí có skill phụ trách, cộng một skill ghi góp ý.

| Vị trí | Skill | Công cụ Excel |
|---|---|---|
| Quyền Trưởng Ban Điều hành Dự án Hạ tầng giao thông; Phó Ban Điều hành Dự án Hạ tầng giao thông | `thienan-ban-dieu-hanh-ha-tang` | danh_muc, nguon_luc |
| Chỉ huy trưởng; Chỉ huy trưởng (hạ tầng); Chỉ huy phó (hạ tầng) | `thienan-chi-huy-truong-ha-tang` | tien_do_cpm, ke_hoach_vat_tu |
| Chỉ huy phó (M&E); Kỹ sư M&E | `thienan-me-ha-tang` | tien_do_cpm, ke_hoach_vat_tu |
| Kỹ thuật công trình | `thienan-ky-thuat-cong-trinh-ha-tang` | boc_khoi_luong, ke_hoach_vat_tu |
| Nhân viên An toàn lao động | `thienan-an-toan-cong-truong-ha-tang` | theo_doi_han |
| Kỹ sư Trắc đạc | `thienan-trac-dac-ha-tang` | boc_khoi_luong |
| Nhân viên Điện nước công trường | `thienan-dien-nuoc-cong-truong-ha-tang` |  |
| Trưởng Bộ phận Cây xanh | `thienan-cay-xanh-ha-tang` | ke_hoach_vat_tu, theo_doi_han |
| Cả phòng | `thienan-gop-y-ha-tang-giao-thong` | |

> Phần việc từng vị trí đang suy từ tên chức danh và thông lệ ngành. Người phụ trách phòng cần duyệt và điền `shared/quy-dinh-phong.md` trước khi dùng rộng. Căn cứ pháp lý rà ngày 29/12/2026, chưa đối chiếu bản ký số.

## Cài đặt

Ứng dụng Claude: **Plugin › Thêm › Thêm marketplace**, nhập `sondev01/thienan-ha-tang-giao-thong`.

Claude Code:

```
/plugin marketplace add sondev01/thienan-ha-tang-giao-thong
/plugin install thienan-ha-tang-giao-thong@thienan-ha-tang-giao-thong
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
