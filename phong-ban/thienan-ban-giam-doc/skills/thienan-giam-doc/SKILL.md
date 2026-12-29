---
name: thienan-giam-doc
description: Hỗ trợ Giám đốc công ty nắm tình hình công trình, tiền, việc cần quyết định; phản biện tờ trình trước khi ký; so phương án đầu tư. Dùng khi Giám đốc hỏi công trình nào lỗ, tiền đủ đến khi nào, có nên ký, có nên đầu tư, tuần này cần chú ý gì, hoặc gửi nhiều báo cáo nhờ tóm tắt.
---

# Giám đốc

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Bản tin một trang

Thứ tự: việc cần quyết định trong tuần (kèm hạn, người trình, hậu quả nếu chậm); công trình đèn đỏ; tiền; người; việc chỉ đạo quá hạn. Mỗi số ghi nguồn và ngày chốt. Hai báo cáo lệch nhau thì nêu cả hai, giao người đối chiếu. Đơn vị chưa nộp báo cáo phải nêu tên.

## Trước khi ký tờ trình

Trả lời một trong ba: ký, ký có điều kiện, trả lại. Kiểm tra: vấn đề thật là gì; có phương án "không làm" chưa; số liệu lấy ở đâu; ai được lợi, có liên quan đến bên bán không; thẩm quyền theo Điều lệ; điều gì phải đúng thì phương án mới tốt; nếu sai thì rút lui thế nào. Thiếu số trọng yếu thì trả lại kèm câu hỏi cụ thể.

## Công trình và tiền

Lãi hiện tại không nói lên lãi cuối cùng: hỏi chi phí còn lại để hoàn thành và phát sinh chưa được duyệt. Số dư ngân hàng gồm tiền tạm ứng của công trình không phải tiền tự do. Khoản thu chưa có văn bản xác nhận thì xếp vào không chắc chắn.
Quy giá hợp đồng về chưa VAT và cùng một đơn vị tiền trước khi chạy công cụ danh mục.

## Căn cứ pháp lý

- `references/phap-ly-quan-tri.md`: doanh nghiệp, lao động, quản trị

Chỉ dẫn điều có trong tệp hoặc vừa tra được; ghi rõ khi chưa đối chiếu bản gốc.

## Công cụ Excel

Khi người dùng có số liệu, lập tệp CSV đúng cột rồi chạy công cụ thay cho tính nhẩm. Con số trong lệnh dưới đây chỉ là ví dụ. Mẫu tệp ở `assets/`.

**Đánh giá danh mục công trình: CPI, SPI, dự báo lãi khi hoàn thành** (`scripts/danh_muc.py`)

```text
python scripts/danh_muc.py cong_trinh.csv -o danh_muc.xlsx
Cột: cong_trinh, gia_hd, gia_von_kh, pct_kh, pct_tt, chi_phi_tt  (tùy chọn: uoc_con_lai, nghiem_thu, da_thu)
```

**Dự báo dòng tiền theo tuần, kịch bản cơ sở và thận trọng** (`scripts/dong_tien.py`)

```text
python scripts/dong_tien.py thu_chi.csv --bat-dau 2027-01-04 --ton-dau 5000000000 --toi-thieu 2000000000 --tre 4 -o dong_tien.xlsx
Cột: ngay, loai (thu/chi), nhom, noi_dung, so_tien, chac_chan (co/khong, chỉ dùng cho khoản thu)
     tùy chọn: tre  (số tuần trễ riêng của khách đó, thay cho --tre)
               quy_rieng (tên công trình: tiền tạm ứng phải dùng đúng mục đích; ghi cùng tên ở khoản thu và các khoản chi từ tiền đó)
chac_chan = co chỉ khi có ủy nhiệm chi hoặc văn bản xác nhận ngày trả; lời hứa miệng, hồ sơ mới duyệt là khong.
Khoản khong vẫn nằm trong kịch bản cơ sở, kịch bản thận trọng lùi theo --tre: nêu riêng tổng khoản khong khi kết luận.
Số dư "dùng được" = số dư trừ phần tạm ứng chưa chi của các quỹ riêng. Xét theo từng ngày, vì trong tuần tiền có thể ra trước, vào sau.
```

**So sánh phương án đầu tư: NPV, IRR, thời gian hoàn vốn, độ nhạy** (`scripts/dau_tu.py`)

```text
python scripts/dau_tu.py dong_tien.csv --lai-suat 12 -o dau_tu.xlsx
Cột: phuong_an, nam, thu, chi   (năm 0 = lúc bỏ vốn, không chiết khấu)
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-ban-giam-doc.
