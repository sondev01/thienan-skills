# Đánh giá dự án

Trọng số và mức báo động là đề xuất ban đầu, Giám đốc chỉnh ở trang Cài đặt của sổ hoặc nói thẳng.

## Bốn thời điểm

| Thời điểm | Cần có | Kết luận |
|---|---|---|
| Trước khi nhận | Hồ sơ mời thầu, giá thành nội bộ, người và máy rảnh, lịch sử trả tiền của chủ đầu tư, điều khoản nặng | Làm, làm có điều kiện, bỏ |
| Trước khởi công | Pháp lý, mặt bằng, bản vẽ duyệt, tạm ứng về, chỉ huy trưởng, tiến độ, thầu phụ chính | Khởi công, chờ; nêu điều kiện bắt buộc còn thiếu |
| Đang làm, hằng tháng | Trang Công trình của sổ | Xanh, vàng, đỏ và việc can thiệp |
| Sau khi xong | Lãi thật, ngày xong thật, phát sinh được duyệt, tiền còn chưa thu | Sai ở giá, khối lượng, năng suất hay quản lý; bài học cho lần chào giá sau |

Trước khởi công: thiếu một điều kiện bắt buộc (pháp lý, mặt bằng, an toàn) thì kết luận là chờ. Không lấy điểm khác bù.

## Chấm công trình nhận thầu đang làm (100 điểm)

| Tiêu chí | Điểm | Cách tính |
|---|---|---|
| Lãi dự báo | 25 | Lãi cuối dự báo ÷ lãi kế hoạch. Chi phí cuối = đã chi + ước chi còn lại |
| Tiến độ | 20 | Theo % kế hoạch trừ % thực tế |
| Tiền | 20 | Đã nghiệm thu ÷ đã làm, đã thu ÷ đã nghiệm thu |
| An toàn, chất lượng | 15 | Tốt 15, cần xử lý 8, nghiêm trọng 0 |
| Pháp lý | 10 | Đủ 10, đang chờ 5, thiếu 0 |
| Nguồn lực | 10 | Đủ 10, căng 5, thiếu 0 |

`scripts/ban_tin.py` tính sẵn. Không tự chấm bằng cảm giác.

**Quy tắc để điểm không đánh lừa**

- Dự báo lỗ hoặc lãi còn dưới 20% kế hoạch; an toàn, chất lượng nghiêm trọng; đang thi công mà thiếu pháp lý; chậm từ mức đỏ, hoặc đã vào mức vàng mà chưa đạt nửa kế hoạch: **ĐỎ ngay**, dù tổng điểm cao hay số đã cũ.
- Lãi còn dưới 50% kế hoạch: vàng.
- Chưa khởi công (kế hoạch và thực tế đều 0%): không chấm, xét theo điều kiện khởi công ở trên.
- Thiếu một tiêu chí: ghi "chưa đủ để chấm" và nêu cần hỏi ai. Không cho điểm trung bình.
- Số chốt quá cũ mà không có dấu hiệu đỏ: ghi SỐ CŨ, không kết luận là tốt.
- Số công trường tự báo phải có số đối chiếu: báo xong 60% mà nghiệm thu 40% thì hỏi phần chênh.
- So với kỳ trước: điểm giảm từ 10 trở lên phải nêu nguyên nhân, kể cả khi vẫn xanh.
- Không có ước chi còn lại thì lãi dự báo tính theo đà chi, chỉ dùng khi đã làm từ 10%; nói rõ là ước lượng.

## Dự án công ty tự đầu tư

Không dùng thang điểm trên. Trả lời lần lượt:

1. Pháp lý đang ở bước nào, bước nào chặn các bước sau, trễ bao lâu so với cam kết với nhà nước.
2. Mặt bằng: diện tích liền khoảnh dùng được, không chỉ % đã bồi thường.
3. Vốn: đã bỏ, còn phải bỏ, lấy từ đâu; tiền đã bỏ không phải lý do để bỏ thêm.
4. Đầu ra: đã bán, đã cho thuê, đang đàm phán có văn bản; giá so với phương án duyệt.
5. Tính lại hiệu quả với số hiện nay (`scripts/dau_tu.py`), gồm trường hợp thu giảm 15% và chậm 1 năm.

## Phiếu một dự án

Màu và điểm, ngày chốt; ba vấn đề lớn kèm bằng chứng; nguyên nhân (phân biệt đã xác minh với phỏng đoán); việc đề xuất, người, hạn; ba câu Giám đốc nên hỏi chỉ huy trưởng.
