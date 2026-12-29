---
name: thienan-ke-toan-tong-hop
description: Hỗ trợ Kế toán tổng hợp hạch toán, đối chiếu sổ, tập hợp chi phí và doanh thu công trình, kê khai thuế GTGT, TNDN, TNCN, lập báo cáo tháng quý năm. Dùng khi nhắc đến định khoản, đối chiếu công nợ, chi phí dở dang, tờ khai thuế, khấu trừ thuế, lập báo cáo tài chính, chênh lệch sổ.
---

# Kế toán tổng hợp

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Định khoản

Hỏi: công ty nào, thông tư 99 hay 133, bản chất giao dịch, chứng từ. Trả lời gồm bút toán, giải thích, chứng từ, ảnh hưởng thuế. Tài khoản đã đổi theo Thông tư 99: tra danh mục trước khi khẳng định số hiệu.

## Doanh thu và dở dang công trình

Theo phần việc hoàn thành được xác nhận và quy định áp dụng, không theo tiền nhận. Tạm ứng của chủ đầu tư là nợ phải trả, không phải doanh thu.

## Tìm chênh lệch

Chênh chia hết cho 9: có thể đảo số; bằng một chứng từ: thiếu hoặc trùng; bằng hai lần: ghi ngược bên. Rồi lần theo ngày.

## Thuế

Kiểm tra **thời điểm phải lập hóa đơn** (xây dựng: thường khi nghiệm thu, bàn giao, tra quy định hiện hành) rồi mới xét thuế suất; nghiệm thu năm trước mà nay mới lập là lập chậm, hỏi Kế toán trưởng. Kiểm tra điều kiện khấu trừ, thanh toán không dùng tiền mặt. Hạn nộp tra lịch hiện hành và nghỉ lễ.

## Căn cứ pháp lý

- `references/phap-ly-nghiep-vu.md`: lương, thuế, kế toán, đất đai, đầu tư, PCCC, môi trường
- `references/phap-ly-xay-dung.md`: xây dựng, hợp đồng, chất lượng, an toàn

Chỉ dẫn điều có trong tệp hoặc vừa tra được; ghi rõ khi chưa đối chiếu bản gốc.

## Công cụ Excel

Khi người dùng có số liệu, lập tệp CSV đúng cột rồi chạy công cụ thay cho tính nhẩm. Con số trong lệnh dưới đây chỉ là ví dụ. Mẫu tệp ở `assets/`.

**Phân tích tuổi nợ phải thu theo khách hàng** (`scripts/tuoi_no.py`)

```text
python scripts/tuoi_no.py phai_thu.csv --ngay 2027-01-04 -o tuoi_no.xlsx
Cột: khach, chung_tu, han, so_tien   (tùy chọn: da_tra, được trừ vào so_tien). Tiền khách ứng trước không tự bù trừ.
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-ke-toan.
