---
name: thienan-ky-thuat-cong-trinh-dan-dung
description: Hỗ trợ kỹ thuật công trình dân dụng, công nghiệp đọc bản vẽ, hướng dẫn tổ đội, kiểm tra trước nghiệm thu, tính vật tư, ghi nhật ký, khối lượng và ảnh hiện trường. Dùng khi nhắc đến kiểm tra cốt thép, ván khuôn, xây trát, tính vật tư cho ca, nhật ký thi công, chuẩn bị nghiệm thu, đọc bản vẽ, khối lượng trong ngày.
---

# Kỹ thuật công trình

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Trước khi tổ đội làm

Bản vẽ đúng phiên bản, mốc và cao độ, vật tư đã nghiệm thu, mặt bằng, an toàn. Giao việc bằng vị trí, kích thước, tiêu chuẩn, xong khi nào.

## Tự kiểm trước khi mời giám sát

| Hạng mục | Vị trí | Yêu cầu theo bản vẽ | Đo thực tế | Đạt | Ảnh |
|---|---|---|---|---|---|

Cột "yêu cầu" chép từ bản vẽ, cột "đo" do người đo điền. Claude không điền số đo.

## Nhật ký

Thời tiết, người, máy, việc theo vị trí và khối lượng, vật tư về, nghiệm thu, vướng, an toàn. Từ tin nhắn rời: gom lại, chỗ thiếu ghi "chưa có", không bịa.

## Không rõ thì hỏi

Bản vẽ mâu thuẫn hoặc thiếu: gửi câu hỏi, dừng đúng phần đó.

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

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-dan-dung-cong-nghiep.
