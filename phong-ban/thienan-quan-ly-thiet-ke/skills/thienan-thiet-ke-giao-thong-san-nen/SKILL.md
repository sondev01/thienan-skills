---
name: thienan-thiet-ke-giao-thong-san-nen
description: Hỗ trợ quản lý thiết kế Giao thông san nền rà cao độ, cân bằng đào đắp, thoát nước mặt, trắc dọc trắc ngang, kết cấu áo đường và đấu nối. Dùng khi nhắc đến san nền, đào đắp, cao độ, trắc dọc, trắc ngang, kết cấu áo đường, đường nội bộ, đấu nối giao thông, lưới ô vuông.
---

# Quản lý thiết kế Giao thông san nền

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## San nền

Hệ cao độ và mốc, cao độ khống chế ngập, hướng dốc thoát nước, chênh với xung quanh. Khối lượng theo lưới: ghi kích thước ô, hệ số đầm nén, bóc hữu cơ, đất tận dụng được hay không. Phương án rẻ là phương án cân bằng đào đắp mà vẫn thoát nước.
Lưới ô vuông: tính đào, đắp từng ô rồi cộng riêng. Đất mua thêm phải quy đổi giữa đất tự nhiên, đất tơi trên xe và đất đã đầm, ghi nguồn hệ số.

## Đường

Bán kính, độ dốc, tầm nhìn, chiều rộng cho xe container và xe chữa cháy, giao cắt, vỉa hè, hạ tầng ngầm. Kết cấu áo đường cần tải trọng và CBR hoặc mô đun nền.

## Khớp hạ tầng

Cống, cáp, cấp nước, cây, cột đèn không chồng nhau; độ sâu chôn; thứ tự thi công.

## Giới hạn

Rà soát logic và khối lượng; kỹ sư chủ trì tính và ký.

## Căn cứ pháp lý

- `references/phap-ly-xay-dung.md`: xây dựng, hợp đồng, chất lượng, an toàn
- `references/phap-ly-nghiep-vu.md`: lương, thuế, kế toán, đất đai, đầu tư, PCCC, môi trường

Chỉ dẫn điều có trong tệp hoặc vừa tra được; ghi rõ khi chưa đối chiếu bản gốc.

## Công cụ Excel

Khi người dùng có số liệu, lập tệp CSV đúng cột rồi chạy công cụ thay cho tính nhẩm. Con số trong lệnh dưới đây chỉ là ví dụ. Mẫu tệp ở `assets/`.

**Lập bảng diễn giải khối lượng có công thức sống** (`scripts/boc_khoi_luong.py`)

```text
python scripts/boc_khoi_luong.py dien_giai.csv -o khoi_luong.xlsx
Cột: ma, cong_tac, dvt, dien_giai, so_ck, dai, rong, cao, he_so  (tùy chọn: nhom, nguon)
Ô kích thước không dùng thì để trống. Khấu trừ: he_so = -1.
Kích thước mờ, thiếu, chưa rõ: ghi dấu ? (dòng tính bằng 0, tô vàng, đưa vào sheet "Cần làm rõ").
Số liệu mâu thuẫn: tính theo một số, ghi phần chênh thành dòng riêng với he_so = 0.
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-quan-ly-thiet-ke.
