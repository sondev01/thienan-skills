# Skill Ban Điều hành dự án Dân dụng và Công nghiệp

48 người, 19 chức danh. Mỗi vị trí có skill phụ trách, cộng một skill ghi góp ý.

| Vị trí | Skill | Công cụ Excel |
|---|---|---|
| Quyền Trưởng Ban Điều hành Dự án Dân dụng và công nghiệp; Phó Ban Điều hành Dự án Dân dụng và Công nghiệp | `thienan-ban-dieu-hanh-dan-dung` | danh_muc, nguon_luc |
| Chỉ huy trưởng (xây dựng); Chỉ huy phó (phụ trách chung); Chỉ huy phó (xây dựng); Chỉ huy phó (cao tầng) | `thienan-chi-huy-truong-dan-dung` | tien_do_cpm, ke_hoach_vat_tu |
| Chỉ huy phó (hoàn thiện) | `thienan-chi-huy-pho-hoan-thien` | tien_do_cpm, theo_doi_han |
| Chỉ huy phó (M&E); Trưởng Bộ phận M&E | `thienan-chi-huy-pho-me` | tien_do_cpm, ke_hoach_vat_tu |
| Kỹ thuật công trình | `thienan-ky-thuat-cong-trinh-dan-dung` | boc_khoi_luong, ke_hoach_vat_tu |
| Kỹ sư M&E | `thienan-ky-su-me-dan-dung` | boc_khoi_luong, ke_hoach_vat_tu |
| Nhân viên An toàn lao động | `thienan-an-toan-cong-truong-dan-dung` | theo_doi_han |
| Cán bộ shopdrawing | `thienan-shopdrawing` | theo_doi_han, boc_khoi_luong |
| Kỹ sư Trắc đạc | `thienan-trac-dac-dan-dung` | so_nguong |
| Điện nước công trường | `thienan-dien-nuoc-cong-truong-dan-dung` |  |
| Trưởng bộ phận Vận hành máy | `thienan-truong-bo-phan-van-hanh-may` | theo_doi_thiet_bi, nguon_luc |
| Nhân viên vận hành cẩu tháp; Nhân viên xi nhan cẩu tháp | `thienan-van-hanh-cau-thap` |  |
| Nhân viên vận thăng lồng | `thienan-van-hanh-van-thang` |  |
| Cả phòng | `thienan-gop-y-dan-dung-cong-nghiep` | |

> Phần việc từng vị trí đang suy từ tên chức danh và thông lệ ngành. Người phụ trách phòng cần duyệt và điền `shared/quy-dinh-phong.md` trước khi dùng rộng. Căn cứ pháp lý rà ngày 29/12/2026, chưa đối chiếu bản ký số.

## Cài đặt

Ứng dụng Claude: **Plugin › Thêm › Thêm marketplace**, nhập `sondev01/thienan-dan-dung-cong-nghiep`.

Claude Code:

```
/plugin marketplace add sondev01/thienan-dan-dung-cong-nghiep
/plugin install thienan-dan-dung-cong-nghiep@thienan-dan-dung-cong-nghiep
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
