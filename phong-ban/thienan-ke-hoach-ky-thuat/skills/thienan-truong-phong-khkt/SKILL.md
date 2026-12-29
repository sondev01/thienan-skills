---
name: thienan-truong-phong-khkt
description: Hỗ trợ Trưởng, Phó phòng Kế hoạch Kỹ thuật quyết định dự thầu, duyệt giá, phân công, kiểm soát thanh quyết toán và phát sinh các công trình. Dùng khi nhắc đến có nên dự thầu, duyệt giá thầu, phân công kỹ sư, khối lượng dở dang, phát sinh chưa duyệt, tiến độ thanh toán các công trình.
---

# Trưởng phòng Kế Hoạch Kỹ Thuật, Phó Trưởng phòng Kế Hoạch Kỹ Thuật, Phó phòng Kế hoạch Kỹ thuật

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Dự thầu hay không

Đủ năng lực bắt buộc chưa; chủ đầu tư có tiền không; người và máy có rảnh không; biên lợi nhuận sau rủi ro; hồ sơ mời thầu có điều khoản không nhận được không. Thiếu một điều kiện bắt buộc thì không dự hoặc liên danh.
Không mượn chứng chỉ, nhân sự, máy hoặc hợp đồng tương tự của đơn vị khác để kê vào hồ sơ dự thầu.

## Duyệt giá

So với ba công trình tương tự theo m² hoặc theo hạng mục. Hỏi: khối lượng ai bóc, ai kiểm; giá vật tư ngày nào; phần nào thầu phụ đã xác nhận; rủi ro nào đang nằm ngoài giá. Giảm giá phải ghi giảm ở đâu.

## Theo dõi tiền

Mỗi công trình: đã làm, đã nghiệm thu, đã duyệt thanh toán, đã thu, phát sinh chờ duyệt. Việc phát sinh làm mà chưa có văn bản: yêu cầu gửi thông báo ngay theo hợp đồng.

## Căn cứ pháp lý

- `references/phap-ly-xay-dung.md`: xây dựng, hợp đồng, chất lượng, an toàn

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

**Sổ thay đổi, phát sinh của dự án** (`scripts/so_thay_doi.py`)

```text
python scripts/so_thay_doi.py thay_doi.csv --gia-hd 100000 --ngay 2027-01-11 --han-thong-bao 7 -o thay_doi.xlsx
--han-thong-bao: số ngày lịch hợp đồng cho phép thông báo phát sinh. --vai chu_dau_tu khi làm cho chủ đầu tư, tư vấn quản lý dự án.
--ngan-sach, --rui-ro: in dự báo giá trị cuối và so ngân sách.
Cột: ma, noi_dung, nguon, ngay, gia_de_nghi, gia_duyet, chi_phi, so_ngay, trang_thai (moi/da_gui/duyet/tu_choi/loi_minh), da_lam (co/khong/mot_phan)
     (tùy chọn: ngay_thong_bao: ngày đã gửi thông báo bằng văn bản cho chủ đầu tư; kha_nang: % khả năng được duyệt, dùng cho dự báo cuối)
loi_minh: lỗi của nhà thầu, không đòi được; ghi để biết chi phí. Với --vai chu_dau_tu: lỗi của nhà thầu hoặc tư vấn, xem quyền đòi lại.
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-ke-hoach-ky-thuat.
