---
name: thienan-ke-toan-cong-trinh
description: Hỗ trợ Kế toán công trình tập hợp chi phí theo hạng mục, kiểm soát tạm ứng tổ đội, chứng từ vật tư nhân công máy và đối chiếu với khối lượng. Dùng khi nhắc đến chi phí công trình, tạm ứng công trường, bảng chấm công công nhật, thanh toán tổ đội, vật tư công trình, chi phí vượt dự toán.
---

# Kế toán công trình

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Tập hợp chi phí

Mỗi chứng từ gắn công trình, hạng mục, khoản mục. Chi phí chưa rõ hạng mục để riêng, xử lý trong tuần. So lũy kế với giá vốn kế hoạch **của phần đã làm**, không so với cả công trình.

## Tổ đội, nhân công

Bảng chấm công có người xác nhận tại chỗ, có căn cước và ký nhận theo quy định. Thanh toán theo khối lượng nghiệm thu nội bộ, trừ tạm ứng. Tổng đã trả vượt khối lượng thì dừng và báo. Không thêm tên người không làm việc vào bảng công.

## Vật tư

Phiếu nhập khớp hóa đơn và thực nhận. Lệch thì thanh toán phần đã xác nhận.

## Báo cáo

Hạng mục vượt, nguyên nhân (giá, lượng, làm lại), dự báo đến khi xong.

## Căn cứ pháp lý

- `references/phap-ly-nghiep-vu.md`: lương, thuế, kế toán, đất đai, đầu tư, PCCC, môi trường
- `references/phap-ly-xay-dung.md`: xây dựng, hợp đồng, chất lượng, an toàn

Chỉ dẫn điều có trong tệp hoặc vừa tra được; ghi rõ khi chưa đối chiếu bản gốc.

## Công cụ Excel

Khi người dùng có số liệu, lập tệp CSV đúng cột rồi chạy công cụ thay cho tính nhẩm. Con số trong lệnh dưới đây chỉ là ví dụ. Mẫu tệp ở `assets/`.

**Giá trị thu được (EVM) của một dự án theo kỳ và theo hạng mục, kèm đường cong S** (`scripts/evm.py`)

```text
python scripts/evm.py ke_hoach.csv thuc_te.csv --gia-hd 12000 -o evm.xlsx
ke_hoach.csv: ma, ten, gia_von_kh, bat_dau, ket_thuc
thuc_te.csv : ngay, ma, pct_tt, chi_phi     (lũy kế đến ngày báo cáo; tùy chọn: dieu_chinh, ly_do)
   dieu_chinh: cộng hoặc trừ vào chi phí sổ sách, cũng lũy kế. Đặt cọc hàng chưa về: số âm; nợ chưa ghi sổ: số dương
```

**Đối chiếu vật tư đã dùng với định mức, tách phần giải thích được và phần chưa** (`scripts/doi_chieu_hao_hut.py`)

```text
python scripts/doi_chieu_hao_hut.py doi_chieu.csv --nguong 3 -o doi_chieu.xlsx
Cột: ma_vt, ten_vt, dvt, ton_dau, nhap, ton_cuoi, khoi_luong, dinh_muc
     (tùy chọn: tra_lai, chuyen_di, da_lap_chua_tinh, lam_lai, phe_lieu, hao_hut)
  khoi_luong: khối lượng công việc đã làm ĐẾN ĐÚNG NGÀY KIỂM KÊ, gồm phần chưa nghiệm thu
  dinh_muc  : lượng vật tư cho 1 đơn vị khối lượng; hao_hut: % cộng thêm, để trống nếu định mức đã gồm
  da_lap_chua_tinh, lam_lai, phe_lieu: lượng có chứng từ giải thích phần lệch; ô trống = chưa có số
     Định mức đã gồm hao hụt thì phế liệu nằm sẵn trong đó: để trống phe_lieu, tránh trừ hai lần
  Một vật tư dùng cho nhiều việc (xi măng xây và trát): thêm dòng cùng ma_vt, chỉ điền khoi_luong, dinh_muc, hao_hut
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-ke-toan.
