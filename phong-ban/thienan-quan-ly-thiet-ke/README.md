# Skill Phòng Quản lý Thiết kế

6 người, 5 chức danh. Mỗi vị trí có skill phụ trách, cộng một skill ghi góp ý.

| Vị trí | Skill | Công cụ Excel |
|---|---|---|
| Trưởng phòng Quản lý thiết kế; Phó phòng Quản lý thiết kế | `thienan-truong-phong-thiet-ke` | so_thay_doi, theo_doi_han |
| Quản lý thiết kế Kiến Trúc | `thienan-quan-ly-kien-truc` | theo_doi_han |
| Kiến trúc sư Quy hoạch | `thienan-kien-truc-su-quy-hoach` |  |
| Quản lý thiết kế Giao thông san nền | `thienan-thiet-ke-giao-thong-san-nen` | boc_khoi_luong |
| Cả phòng | `thienan-gop-y-quan-ly-thiet-ke` | |

> Phần việc từng vị trí đang suy từ tên chức danh và thông lệ ngành. Người phụ trách phòng cần duyệt và điền `shared/quy-dinh-phong.md` trước khi dùng rộng. Căn cứ pháp lý rà ngày 29/12/2026, chưa đối chiếu bản ký số.

## Cài đặt

Ứng dụng Claude: **Plugin › Thêm › Thêm marketplace**, nhập `sondev01/thienan-quan-ly-thiet-ke`.

Claude Code:

```
/plugin marketplace add sondev01/thienan-quan-ly-thiet-ke
/plugin install thienan-quan-ly-thiet-ke@thienan-quan-ly-thiet-ke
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
