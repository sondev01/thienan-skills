# Skill Phòng Hành chính Nhân sự

24 người, 16 chức danh. Mỗi vị trí có skill phụ trách, cộng một skill ghi góp ý.

| Vị trí | Skill | Công cụ Excel |
|---|---|---|
| Trưởng phòng HCNS; Phó phòng HCNS | `thienan-truong-phong-hcns` |  |
| Trưởng nhóm C&B; Chuyên viên C&B | `thienan-c-va-b` | bang_luong |
| Chuyên viên Tuyển dụng | `thienan-tuyen-dung` |  |
| Chuyên viên Đào tạo | `thienan-dao-tao` |  |
| Chuyên viên Truyền thông nội bộ | `thienan-truyen-thong-noi-bo` |  |
| Chuyên viên thiết kế tổ chức | `thienan-thiet-ke-to-chuc` |  |
| Trưởng nhóm Hành chính; Nhân viên Hành chính | `thienan-hanh-chinh` | theo_doi_han |
| Nhân viên Lễ tân | `thienan-le-tan` |  |
| Nhân viên Văn thư lưu trữ | `thienan-van-thu-luu-tru` | theo_doi_han |
| Nhân viên IT | `thienan-it-ho-tro` | theo_doi_han |
| Chuyên viên triển khai phần mềm | `thienan-trien-khai-phan-mem` | theo_doi_han |
| Nhân viên tạp vụ | `thienan-tap-vu` |  |
| Nhân viên Lái xe | `thienan-lai-xe` | theo_doi_han |
| Cả phòng | `thienan-gop-y-hanh-chinh-nhan-su` | |

> Phần việc từng vị trí đang suy từ tên chức danh và thông lệ ngành. Người phụ trách phòng cần duyệt và điền `shared/quy-dinh-phong.md` trước khi dùng rộng. Căn cứ pháp lý rà ngày 29/12/2026, chưa đối chiếu bản ký số.

## Cài đặt

Ứng dụng Claude: **Plugin › Thêm › Thêm marketplace**, nhập `sondev01/thienan-hanh-chinh-nhan-su`.

Claude Code:

```
/plugin marketplace add sondev01/thienan-hanh-chinh-nhan-su
/plugin install thienan-hanh-chinh-nhan-su@thienan-hanh-chinh-nhan-su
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
