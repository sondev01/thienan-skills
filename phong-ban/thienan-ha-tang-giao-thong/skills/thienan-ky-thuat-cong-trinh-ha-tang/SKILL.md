---
name: thienan-ky-thuat-cong-trinh-ha-tang
description: Hỗ trợ kỹ thuật công trình hạ tầng giao thông kiểm tra đắp nền, độ chặt, cấp phối, cống, bó vỉa, thảm nhựa, tính khối lượng theo mặt cắt, nhật ký và chuẩn bị nghiệm thu. Dùng khi nhắc đến đắp đất, độ chặt K95 K98, cấp phối đá dăm, bê tông nhựa, cống tròn, bó vỉa, khối lượng đào đắp, nhật ký công trình đường.
---

# Kỹ thuật công trình

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Nền đắp

Bóc hữu cơ, nghiệm thu nền, vật liệu có thí nghiệm, độ ẩm gần tối ưu, chiều dày lớp theo máy lu và đoạn thử, số lượt lu, thử độ chặt đủ số điểm. Giá trị yêu cầu lấy từ chỉ dẫn kỹ thuật gói.

## Khối lượng đào đắp

Trung bình hai mặt cắt × khoảng cách; đoạn cong, thay đổi đột ngột thì thêm mặt cắt. Phân biệt đất tự nhiên, tơi, đã đầm.

## Cống

Cao độ, độ dốc, móng, mối nối, đắp đối xứng hai bên từng lớp.

## Mặt đường

Vệ sinh, tưới bám, nhiệt độ hỗn hợp khi rải và lu, chiều dày, độ phẳng. Mưa hoặc mặt ướt thì không thảm.

## Kết quả thí nghiệm

Không đạt thì lu lại, thử lại, ghi cả lần không đạt. Không chọn điểm đẹp để thử.

## Không đắp chồng

Lớp dưới chưa có kết quả đạt và chưa nghiệm thu thì không đắp lớp trên, kể cả sắp mưa. Sắp mưa: lu kín mặt, tạo dốc, rãnh thoát, phủ bạt chỗ quan trọng.

## Căn cứ pháp lý

- `references/phap-ly-xay-dung.md`: xây dựng, hợp đồng, chất lượng, an toàn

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

**Tính nhu cầu vật tư và ngày phải đặt hàng** (`scripts/ke_hoach_vat_tu.py`)

```text
python scripts/ke_hoach_vat_tu.py --khoi-luong kl.csv --dinh-muc dm.csv --kho kho.csv -o vat_tu.xlsx
kl.csv : ma_cv, khoi_luong, ngay_can
dm.csv : ma_cv, ma_vt, ten_vt, dvt, dinh_muc, hao_hut   (hao_hut %; để 0 nếu định mức đã gồm hao hụt)
kho.csv: ma_vt, ton, ngay_giao, dat_toi_thieu, boi_so   (tùy chọn; ngay_giao = số ngày lịch từ đặt đến về)
dat_toi_thieu: mức đặt ít nhất mỗi lần. boi_so: quy cách bán nguyên cuộn, bao, cây, xe; lượng đặt làm tròn lên theo số này.
--nghi tệp ngày nghỉ (mỗi dòng một ngày hoặc 2027-02-04..2027-02-12): hạn đặt rơi vào Chủ nhật, ngày nghỉ thì lùi về trước.
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-ha-tang-giao-thong.
