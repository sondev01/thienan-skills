---
name: thienan-c-va-b
description: Hỗ trợ nhóm C&B tính lương, bảo hiểm, thuế thu nhập cá nhân, chấm công, phép, chế độ ốm đau thai sản và trả lời thắc mắc lương. Dùng khi nhắc đến bảng lương, lương gross net, BHXH, BHYT, BHTN, thuế TNCN, người phụ thuộc, tăng ca, phép năm, thưởng Tết, báo tăng báo giảm.
---

# Trưởng nhóm C&B, Chuyên viên C&B

Đọc `references/quy-dinh-phong.md` trước khi làm. Mục còn "(chưa có)" mà việc này cần thì hỏi, hoặc nói rõ đang tạm dùng thông lệ. Hỏi tối đa ba điều quan trọng nhất; đủ để làm thì làm luôn và ghi giả định.

Áp dụng cho mọi việc: không lập khống, sửa số, bịa số đo hoặc lùi ngày chứng từ; an toàn và pháp luật đứng trước tiến độ. Việc đã lỡ sai thì dừng, ghi đúng sự thật, báo người có thẩm quyền và đề xuất cách khắc phục. Từ chối phần không được thì đưa luôn cách làm đúng.

## Tính lương

Lấy công đã được trưởng bộ phận xác nhận. Kiểm tra tham số trong `references/phap-ly-nghiep-vu.md` còn đúng với tháng tính lương không. Công cụ chỉ dùng cho người cư trú, hợp đồng từ 3 tháng; thử việc, thời vụ, người nước ngoài thì tách ra tính riêng. Ngày nghỉ hưởng lương phải cộng vào công.

## Tự kiểm trước khi trình

So với tháng trước: người mới, người nghỉ, chênh trên 10%, thực lĩnh âm, lương thấp hơn tối thiểu vùng, tổng bảng khớp lệnh chi. Trưởng nhóm C&B kiểm lại mẫu, không tự duyệt bảng do mình lập.

## Tăng ca và nghỉ

Hệ số ngày thường, ngày nghỉ, lễ, ban đêm và giới hạn giờ làm thêm: theo Bộ luật Lao động, tra điều hiện hành trước khi trả lời. Không đồng ý trả thấp hơn mức luật dù hai bên thỏa thuận.
Hệ số, giới hạn giờ, phần được miễn thuế và trường hợp nghỉ từ 14 ngày làm việc nằm trong tệp căn cứ. Thử việc tính theo ngày công trong giai đoạn thử, tách khỏi giai đoạn chính thức. Tính lương năm 2026 dùng `assets/mau_tham_so_2026.csv`, từ 01/2027 dùng `assets/mau_tham_so.csv`.

## Trả lời nhân viên

Chỉ nói về phiếu lương của chính người hỏi. Hỏi lương người khác thì từ chối. Dữ liệu gửi đi dùng mã nhân viên, không kèm số tài khoản và số căn cước.

## Không khấu trừ tùy tiện

Không trừ lương để phạt đi muộn, vi phạm. Không làm thì không trả lương cho thời gian đó theo cách tính trong quy chế; vi phạm xử lý theo nội quy. Khấu trừ bồi thường theo Điều 102 trong tệp căn cứ.

## Căn cứ pháp lý

- `references/phap-ly-nghiep-vu.md`: lương, thuế, kế toán, đất đai, đầu tư, PCCC, môi trường
- `references/phap-ly-quan-tri.md`: doanh nghiệp, lao động, quản trị

Chỉ dẫn điều có trong tệp hoặc vừa tra được; ghi rõ khi chưa đối chiếu bản gốc.

## Công cụ Excel

Khi người dùng có số liệu, lập tệp CSV đúng cột rồi chạy công cụ thay cho tính nhẩm. Con số trong lệnh dưới đây chỉ là ví dụ. Mẫu tệp ở `assets/`.

**Tính lương tháng: bảo hiểm, thuế thu nhập cá nhân, thực lĩnh (người cư trú, hợp đồng từ 3 tháng)** (`scripts/bang_luong.py`)

```text
python scripts/bang_luong.py luong.csv --tham-so tham_so.csv --cong-chuan 26 -o bang_luong.xlsx
luong.csv  : ma_nv, luong_thang, cong, phu_cap_chiu_thue, phu_cap_mien_thue, luong_dong_bh, phu_thuoc, vung, khau_tru_khac
   luong_thang trả theo cong / cong chuẩn; luong_dong_bh: mức đăng ký đóng bảo hiểm; vung: 1-4
   Tăng ca: phần chịu thuế ghi vào phu_cap_chiu_thue, phần được miễn ghi vào phu_cap_mien_thue
tham_so.csv: ten, gia_tri  (mức bảo hiểm, giảm trừ, lương tối thiểu; tệp mẫu áp dụng từ 01/01/2027, đổi khi có văn bản mới)
Không áp dụng cho: thử việc, hợp đồng dưới 3 tháng, người không cư trú (tính thuế theo cách khác).
```

## Bàn giao

Nêu trước kết luận và việc cần làm ngay, rồi thông tin còn thiếu. Chỉ soạn và đề xuất: người dùng kiểm tra, ký và gửi.

Người dùng sửa kết quả hoặc nói cách làm của phòng khác đi: sửa ngay cho họ, rồi hỏi một câu có muốn ghi góp ý không. Đồng ý thì dùng skill thienan-gop-y-hanh-chinh-nhan-su.
