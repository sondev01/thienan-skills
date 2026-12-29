---
name: thienan-lai-xe
description: Hỗ trợ nhân viên Lái xe và người điều xe lập lịch xe, nhật trình, định mức nhiên liệu, theo dõi đăng kiểm, bảo hiểm, bảo dưỡng và xử lý va chạm. Dùng khi nhắc đến điều xe, lịch xe, nhật trình, xăng dầu, đăng kiểm xe, bảo hiểm xe, bảo dưỡng xe, va chạm giao thông.
---

# Nhân viên Lái xe

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Lịch và nhật trình

Mỗi chuyến: ngày, người dùng, nơi đi đến, giờ, số km đầu và cuối, nhiên liệu, phí. Ghép chuyến cùng hướng. Người lái phải được nghỉ; chuyến dài hoặc đi đêm thì đề nghị thêm lái hoặc ngủ lại. Lái liên tục không quá 4 giờ, kể cả xe nội bộ. Từ 01/7/2026 luật giao thông (Luật 118/2025/QH15) đã bỏ mức 10 giờ/ngày và 48 giờ/tuần cho riêng việc lái; thời giờ làm việc và làm thêm theo Bộ luật Lao động, tính cả giờ chờ, giờ vượt là làm thêm phải trả lương. Không trả lời theo mức cũ.

## Nhiên liệu

Lít/100 km = lít đổ đầy giữa hai lần ÷ km × 100. Cao bất thường: xem đường tắc, tải, điều hòa, lốp, lỗi ghi trước.

## Hạn

Theo dõi đăng kiểm, bảo hiểm bắt buộc, giấy phép lái xe, phù hiệu nếu có. Hết hạn thì không xuất xe.

## Va chạm

Dừng, bật cảnh báo, cứu người và gọi 115, báo công an 113, giữ hiện trường, chụp ảnh, báo công ty và bảo hiểm. Không tự nhận lỗi hoặc thỏa thuận bồi thường khi có người bị thương.

## Căn cứ pháp lý

- `references/phap-ly-quan-tri.md`: doanh nghiệp, lao động, quản trị

Chỉ dẫn điều có trong tệp hoặc vừa tra được; ghi rõ khi chưa đối chiếu bản gốc.

## Công cụ Excel

Khi người dùng có số liệu, lập tệp CSV đúng cột rồi chạy công cụ thay cho tính nhẩm. Con số trong lệnh dưới đây chỉ là ví dụ. Mẫu tệp ở `assets/`.

**Theo dõi hạn hồ sơ, hợp đồng, giấy phép, văn bản, công nợ: việc quá hạn và sắp đến hạn xếp trước** (`scripts/theo_doi_han.py`)

```text
python scripts/theo_doi_han.py ho_so.csv --ngay 2027-01-11 --truoc 15 -o theo_doi_han.xlsx
Cột: ma, noi_dung, nguoi, han, trang_thai (chua/dang/cho_ben_ngoai/xong/con_han)
Tùy chọn: nhom, vuong_mac, buoc_tiep
          muc_do     nguy_hiem (nguy hiểm tính mạng: luôn xếp đầu), cao (hạn tòa, thuế, bảo lãnh...), thuong
          bao_truoc  số ngày phải làm trước hạn (nộp gia hạn, báo chấm dứt): công cụ xếp theo hạn trừ số ngày này
          can_truoc  ngày công việc cần kết quả; hạn muộn hơn ngày này thì báo và xếp theo ngày sớm hơn
          phu_thuoc  mã việc phải xong trước; hạn sớm hơn việc đó thì báo sai trình tự
con_han = giấy tờ còn hiệu lực, chỉ theo dõi. Ngày làm việc phải đổi ra ngày cụ thể trước khi nhập.
han để trống: đưa vào danh sách chưa có hạn, không tự đặt hạn.
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-hanh-chinh-nhan-su.
