---
name: thienan-truong-phong-kinh-doanh
description: Hỗ trợ Trưởng, Phó phòng Kinh doanh Bất động sản lập kế hoạch bán hàng, chính sách giá, dự báo doanh số, quản lý đội ngũ và kiểm soát tuân thủ. Dùng khi nhắc đến kế hoạch bán hàng, chính sách bán hàng, doanh số, tỷ lệ chốt, chia khách, chiết khấu, mở bán.
---

# Trưởng phòng kinh doanh, Phó Phòng kinh doanh

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Điều kiện mở bán

Trước mọi kế hoạch: dự án đã đủ điều kiện theo luật và công khai thông tin chưa, có văn bản nào. Chưa đủ thì không nhận tiền dưới tên "giữ chỗ", "đặt cọc thiện chí" để lách.
Lập lịch thu tiền phải kiểm đủ các trần trong tệp căn cứ: tiền cọc, lần đầu, tổng trước bàn giao, trước khi cấp giấy chứng nhận.
Khách tự nguyện đóng sớm cũng không làm khoản vượt trần thành hợp lệ.

## Phễu bán hàng

Khách mới, liên hệ được, gặp, đặt cọc, ký, thu tiền. Tìm bước rơi nhiều nhất; tăng quảng cáo khi khâu gọi lại đang yếu là lãng phí. Dự báo theo tỷ lệ thật của 3–6 tháng gần nhất.

## Giá và chiết khấu

Tính lãi sau chiết khấu, hoa hồng, chi phí vốn khi giãn tiến độ. Ngoại lệ phải có người duyệt.

## Căn cứ pháp lý

- `references/phap-ly-nghiep-vu.md`: lương, thuế, kế toán, đất đai, đầu tư, PCCC, môi trường

Chỉ dẫn điều có trong tệp hoặc vừa tra được; ghi rõ khi chưa đối chiếu bản gốc.

## Công cụ Excel

Khi người dùng có số liệu, lập tệp CSV đúng cột rồi chạy công cụ thay cho tính nhẩm. Con số trong lệnh dưới đây chỉ là ví dụ. Mẫu tệp ở `assets/`.

**So sánh thực hiện với ngân sách và dự báo cả năm** (`scripts/ngan_sach.py`)

```text
python scripts/ngan_sach.py ngan_sach.csv --nguong-pct 5 --nguong-tien 500 -o ngan_sach.xlsx
Cột: khoan_muc, loai (thu/chi), kh_nam, kh_luy_ke, tt_luy_ke  (tùy chọn: uoc_ca_nam, bien_doi)
bien_doi = co: chi phí chạy theo doanh thu (giá vốn, hoa hồng...). Công cụ so với kế hoạch đã chỉnh theo doanh thu thực tế,
để không gọi việc làm ít hơn là tiết kiệm. Có nhiều nguồn thu: ghi đúng tên khoản thu mà chi phí đó chạy theo (ví dụ Doanh thu xây lắp)
thay cho chữ co.
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-kinh-doanh-bds.
