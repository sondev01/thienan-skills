# Bộ skill Thiên Ân

Dự án chung gom skill của 23 phòng ban, 142 skill. Thêm **một** link này là cài được skill của mọi phòng.

## Cài đặt

**Ứng dụng Claude:** Plugin › Thêm › **Thêm marketplace**, nhập `sondev01/thienan-skills`, rồi chỉ thêm gói của phòng mình.

**Claude Code:**

```
/plugin marketplace add sondev01/thienan-skills
/plugin install thienan-ke-toan@thienan-skills
```

Mỗi người chỉ nên cài 1–2 gói. Cài cả 23 gói thì Claude phải chọn giữa 142 skill và dễ chọn nhầm. Đã thêm marketplace riêng của phòng thì gỡ ra trước, tránh cài trùng.

## Các phòng ban

| Khối | Phòng ban | Gói cài | Số skill |
|---|---|---|---|
| Điều hành | Ban Giám đốc | [`thienan-ban-giam-doc`](https://github.com/sondev01/thienan-ban-giam-doc) | 3 |
| Điều hành | Ban Trợ lý, Thư ký | [`thienan-tro-ly-thu-ky`](https://github.com/sondev01/thienan-tro-ly-thu-ky) | 8 |
| Văn phòng | Phòng Hành chính Nhân sự | [`thienan-hanh-chinh-nhan-su`](https://github.com/sondev01/thienan-hanh-chinh-nhan-su) | 14 |
| Văn phòng | Phòng Pháp chế | [`thienan-phap-che`](https://github.com/sondev01/thienan-phap-che) | 4 |
| Văn phòng | Phòng Kế toán | [`thienan-ke-toan`](https://github.com/sondev01/thienan-ke-toan) | 5 |
| Văn phòng | Phòng Tài chính | [`thienan-tai-chinh`](https://github.com/sondev01/thienan-tai-chinh) | 4 |
| Đầu tư, kinh doanh | Phòng Đầu tư | [`thienan-dau-tu`](https://github.com/sondev01/thienan-dau-tu) | 4 |
| Đầu tư, kinh doanh | Phòng Quản lý Đất đai | [`thienan-quan-ly-dat-dai`](https://github.com/sondev01/thienan-quan-ly-dat-dai) | 4 |
| Đầu tư, kinh doanh | Phòng Kinh doanh Bất động sản | [`thienan-kinh-doanh-bds`](https://github.com/sondev01/thienan-kinh-doanh-bds) | 8 |
| Đầu tư, kinh doanh | Ban vận hành CCN | [`thienan-van-hanh-ccn`](https://github.com/sondev01/thienan-van-hanh-ccn) | 6 |
| Kỹ thuật, vật tư | Phòng Kế hoạch Kỹ thuật | [`thienan-ke-hoach-ky-thuat`](https://github.com/sondev01/thienan-ke-hoach-ky-thuat) | 14 |
| Kỹ thuật, vật tư | Phòng Quản lý Thiết kế | [`thienan-quan-ly-thiet-ke`](https://github.com/sondev01/thienan-quan-ly-thiet-ke) | 5 |
| Kỹ thuật, vật tư | Phòng Thiết kế (Norvis) | [`thienan-thiet-ke-norvis`](https://github.com/sondev01/thienan-thiet-ke-norvis) | 3 |
| Kỹ thuật, vật tư | Phòng Vật tư số 1 | [`thienan-vat-tu-1`](https://github.com/sondev01/thienan-vat-tu-1) | 5 |
| Kỹ thuật, vật tư | Phòng Vật tư số 2 | [`thienan-vat-tu-2`](https://github.com/sondev01/thienan-vat-tu-2) | 7 |
| Dự án, công trường | Bộ phận Văn phòng dự án | [`thienan-van-phong-du-an`](https://github.com/sondev01/thienan-van-phong-du-an) | 5 |
| Dự án, công trường | Phòng Quản lý Dự án | [`thienan-quan-ly-du-an`](https://github.com/sondev01/thienan-quan-ly-du-an) | 4 |
| Dự án, công trường | Phòng Quản lý dự án số 1 | [`thienan-quan-ly-du-an-so-1`](https://github.com/sondev01/thienan-quan-ly-du-an-so-1) | 2 |
| Dự án, công trường | Đoàn Tư vấn Giám sát | [`thienan-tu-van-giam-sat`](https://github.com/sondev01/thienan-tu-van-giam-sat) | 4 |
| Dự án, công trường | Đoàn Tư vấn Quản lý dự án | [`thienan-tu-van-qlda`](https://github.com/sondev01/thienan-tu-van-qlda) | 6 |
| Dự án, công trường | Ban Điều hành dự án Dân dụng và Công nghiệp | [`thienan-dan-dung-cong-nghiep`](https://github.com/sondev01/thienan-dan-dung-cong-nghiep) | 14 |
| Dự án, công trường | Ban Điều hành Dự án Hạ tầng giao thông | [`thienan-ha-tang-giao-thong`](https://github.com/sondev01/thienan-ha-tang-giao-thong) | 9 |
| Dự án, công trường | Phòng An ninh và An toàn | [`thienan-an-ninh-an-toan`](https://github.com/sondev01/thienan-an-ninh-an-toan) | 4 |

Tra theo việc cần làm: [DANH-MUC.md](DANH-MUC.md).

Rà soát theo vị trí và nghiệp vụ

- [Ma trận vị trí, skill và tình huống kiểm thử](ra-soat/MA-TRAN-VI-TRI.md)
- [Kế hoạch xác nhận nghiệp vụ với từng phòng](ra-soat/KE-HOACH-XAC-NHAN.md)
- Kiểm tra ma trận bằng `node tools/ra_soat_skill.mjs --kiem`. Sau khi cập nhật bản phát hành, tạo lại bằng `node tools/ra_soat_skill.mjs --ghi`.

## Cách tổ chức

- **Repo từng phòng là bản gốc.** Trưởng phòng duyệt nội dung, góp ý và sổ kiểm thử nằm ở đó.
- **Repo này là bản phát hành chung.** Thư mục `phong-ban/` do công cụ chép sang, không sửa trực tiếp.
- `phong-ban.json` ghi danh sách phòng và đúng phiên bản (commit) đang phát hành.

## Phát hành bản mới

1. Sửa và duyệt ở repo của phòng, chạy kiểm tra, đẩy lên GitHub.
2. Ở repo này: `python tools/cap_nhat.py thienan-ke-toan` (bỏ tên phòng để cập nhật tất cả).
3. `python -m unittest discover tests`, xem lại thay đổi, đẩy lên.

Thêm phòng mới: thêm một dòng vào `phong-ban.json` rồi chạy bước 2.

## Lưu ý

- Phần việc từng vị trí đang suy từ tên chức danh. Phòng nào chưa điền `shared/quy-dinh-phong.md` trong repo của mình thì skill còn hỏi lại nhiều.
- Căn cứ pháp lý rà ngày 29/12/2026 qua nguồn thứ cấp, chưa đối chiếu bản ký số.
- Để repo riêng tư. Không đưa giá, lương, số tài khoản, thông tin cá nhân lên đây.
