# Kế hoạch xác nhận độ phủ nghiệp vụ

Ma trận [vị trí](MA-TRAN-VI-TRI.md) phản ánh README của bản phát hành. Các đề xuất dưới đây là câu hỏi rà soát, chưa phải chức danh mới hay quy định đã được công ty duyệt. Trưởng phòng xác nhận phạm vi trước khi quyết định sửa skill hoặc tạo skill.

## Thứ tự xử lý

1. Đối chiếu danh sách chức danh chính thức với cột vị trí. Ghi nhận vị trí kiêm nhiệm, chức danh dùng chung và công việc do phòng khác phụ trách.
2. Điền và duyệt các mục còn trống trong `shared/quy-dinh-phong.md` tại repo gốc của phòng. Bản `phong-ban/` chỉ dùng để phát hành.
3. Với mỗi nghiệp vụ cần xác nhận bên dưới, dùng tình huống mẫu để kiểm tra skill hiện có. Nếu đã xử lý đạt thì giữ skill. Nếu còn thiếu, ưu tiên bổ sung hướng dẫn vào skill đang phụ trách.
4. Chạy kiểm thử của repo gốc, cập nhật bản phát hành theo quy trình trong README và chạy lại kiểm tra ma trận.

## Nội dung cần xác nhận theo phòng

| Phòng | Nghiệp vụ cần kiểm tra | Tiêu chí xác nhận |
|---|---|---|
| Ban Giám đốc | Phân quyền giữa Giám đốc và Phó Giám đốc | Hồ sơ vượt hạn mức phải chuyển đúng người duyệt và nêu căn cứ ủy quyền. |
| Ban Trợ lý, Thư ký | Kế hoạch, chiến lược và sản xuất | Một chỉ đạo có người phụ trách, hạn và nguồn báo cáo rõ ràng. |
| Hành chính Nhân sự | Đánh giá hiệu suất, quan hệ lao động, dữ liệu nhân sự | Xác định người xử lý, bảo mật và bước duyệt khi có khiếu nại. |
| Pháp chế | Hợp đồng, tranh chấp và pháp lý dự án | Hồ sơ có vấn đề đất đai hoặc xây dựng được chuyển đúng chuyên môn, có nguồn căn cứ. |
| Kế toán | Thuế, tài sản cố định và nhiều pháp nhân | Kiểm tra xem skill tổng hợp và kế toán trưởng xử lý được từng kỳ, từng pháp nhân. |
| Tài chính | Dự báo và rủi ro vốn | Tình huống thiếu tiền có dự báo theo kỳ, phương án và giới hạn phê duyệt. |
| Đầu tư | Theo dõi hiệu quả sau đầu tư | So sánh thực tế với phương án được duyệt, ghi nguyên nhân chênh lệch. |
| Quản lý Đất đai | Giao đất, thuê đất và hồ sơ địa chính | Xác nhận phòng có phụ trách ngoài giải phóng mặt bằng hay bàn giao cho đơn vị khác. |
| Kinh doanh Bất động sản | Sau bán, khách thuê và tái ký | Xác định người theo dõi khiếu nại, gia hạn và bàn giao. |
| Vận hành CCN | Bảo trì tài sản và dịch vụ khách thuê | Có lịch, người phụ trách, nhật ký và đường chuyển sự cố. |
| Kế hoạch Kỹ thuật | QS, dự toán và thanh quyết toán | Cùng một thay đổi khối lượng được xử lý nhất quán giữa các vị trí. |
| Quản lý Thiết kế | Phối hợp các bộ môn và phiên bản hồ sơ | Xác định người xử lý xung đột và phiên bản được duyệt. |
| Thiết kế Norvis | Hồ sơ triển khai và thay đổi khi thi công | Xác nhận ai lập chi tiết, ai kiểm tra và ai phê duyệt thay đổi. |
| Vật tư số 1 | Nhà cung cấp và hợp đồng mua | Có tiêu chí so sánh, thẩm quyền duyệt và theo dõi giao hàng. |
| Vật tư số 2 | Kho, thiết bị và kiểm soát hàng hóa | Kiểm tra chênh lệch nhận hàng được ghi nhận và chuyển xử lý đúng vai trò. |
| Văn phòng dự án | Hồ sơ, báo cáo và điều phối | Xác định ranh giới với QLDA, pháp chế và kế toán. |
| Quản lý Dự án | Thay đổi, chi phí, rủi ro, nghiệm thu | Có người lập, kiểm tra và phê duyệt cho từng bước. |
| Quản lý dự án số 1 | Phạm vi của kỹ sư M&E | Xác nhận phòng thực sự chỉ có một chức danh và ai nhận việc ngoài M&E. |
| Tư vấn Giám sát | Phân công xây dựng và MEP | Xác định phạm vi kiểm tra, người ký và cách xử lý công việc ngoài chuyên môn. |
| Tư vấn Quản lý dự án | Ranh giới với chủ đầu tư và nhà thầu | Hồ sơ thay đổi được chuyển đúng chủ thể có quyền quyết định. |
| Điều hành Dân dụng và Công nghiệp | Chất lượng, nghiệm thu và phối hợp | Hồ sơ công việc có người lập, người kiểm tra và bằng chứng nghiệm thu. |
| Điều hành Hạ tầng giao thông | Khối lượng, chất lượng và phối hợp hạ tầng | Xác định trách nhiệm khi có thay đổi khối lượng hoặc bản vẽ. |
| An ninh và An toàn | Trách nhiệm an toàn giữa phòng và công trường | Xác định đầu mối báo cáo, người xử lý và thẩm quyền dừng công việc. |

## Mẫu ghi kết quả cho từng nghiệp vụ

Sao chép mẫu này vào hồ sơ duyệt của phòng. Không điền dữ liệu cá nhân hoặc thông tin nhạy cảm vào repo.

| Trường | Kết quả |
|---|---|
| Phòng và chức danh chính thức | Chờ xác nhận |
| Nghiệp vụ và skill hiện tại | Chờ xác nhận |
| Người lập, kiểm tra, phê duyệt theo chức danh | Chờ xác nhận |
| Tình huống thử và kết quả mong đợi | Chờ xác nhận |
| Kết quả thử thực tế | Chưa chạy |
| Quyết định giữ, sửa hoặc thêm skill | Chờ duyệt |
| Chức danh người duyệt và ngày duyệt | Chờ duyệt |
