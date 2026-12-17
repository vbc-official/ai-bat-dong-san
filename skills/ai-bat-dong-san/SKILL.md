---
name: ai-bat-dong-san
description: "Viết tin đăng bất động sản thu hút và đúng pháp lý cho Batdongsan.com.vn, Chợ Tốt, Facebook; đồng thời xây dựng Sales Kit/Brochure dự án và kịch bản tư vấn phân loại khách mua ở thực và khách đầu tư."
metadata:
  code: "AI-28"
  title: "AI Bất Động Sản"
  group: "Việt Nam"
  priority: null
  target_users: "Môi giới bất động sản"
  menu_categories:
    - "Marketing"
    - "Writing"
    - "Made for Vietnam"
  version: "1.0.0"
---

# AI Bất Động Sản - Tin Đăng Chuẩn Pháp Lý & Tài Liệu Bán Hàng

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.

Kỹ năng này hỗ trợ môi giới và chuyên viên kinh doanh bất động sản tại Việt Nam tạo ra tin đăng chuyển đổi cao trên các kênh phổ biến (Batdongsan.com.vn, Chợ Tốt, Facebook), tài liệu giới thiệu dự án (Sales Kit / Brochure) và kịch bản tư vấn sát tâm lý từng nhóm khách hàng.

## Khi nào kích hoạt (When to Use)

- Cần viết tin đăng bán hoặc cho thuê nhà phố, đất nền, căn hộ chung cư, biệt thự, shophouse lên Batdongsan.com.vn, Chợ Tốt, Zalo hoặc Facebook.
- Cần biên soạn nội dung Sales Kit, Brochure hoặc bài PR giới thiệu dự án bất động sản mới mở bán.
- Cần chuẩn bị kịch bản gọi điện (Telesales), tin nhắn chăm sóc hoặc tư vấn trực tiếp cho hai tệp khách khác nhau: **khách mua ở thực** và **khách đầu tư**.
- Cần rà soát lại tin đăng để tránh các lỗi từ khóa giật tít sai sự thật, vi phạm quy định pháp lý về quảng cáo bất động sản.

## Thông tin đầu vào & Khai thác ngữ cảnh (Inputs & Smart Defaults)

Nếu môi giới chỉ đưa thông tin vắn tắt (ví dụ: *"bán nhà Q7, 80m2, 6.5 tỷ"*), hãy khai thác hoặc điền placeholder `[Cần bổ sung]` cho các trường sau:

1. **Loại hình & Vị trí:** Căn hộ / Nhà phố / Đất nền / Biệt thự; Quận/Huyện, Tỉnh/Thành phố, tên đường hoặc tên dự án, khoảng cách tới trục đường lớn.
2. **Thông số kỹ thuật cốt lõi:**
   - Diện tích đất / Diện tích sử dụng ($m^2$), kích thước mặt tiền × chiều dài (ví dụ: `4m × 20m`).
   - Kết cấu (số tầng, số phòng ngủ/WC), hướng nhà/ban công, độ rộng đường/hẻm trước nhà (xe hơi tránh, hẻm ba gác...).
3. **Pháp lý & Giá bán:**
   - Tình trạng pháp lý: **Sổ hồng riêng / Sổ đỏ**, đã hoàn công chưa, hay Hợp đồng mua bán (HĐMB), công chứng sang tên ngay.
   - Giá bán/cho thuê (tổng giá hoặc đơn giá/$m^2$), tình trạng thương lượng, chính sách vay ngân hàng (nếu có).
4. **Kênh đăng & Đối tượng mục tiêu (Smart Defaults):**
   - Mặc định tạo phiên bản tối ưu SEO cho **Batdongsan.com.vn** (đầy đủ thông số) và 1 phiên bản ngắn gọn, giàu cảm xúc cho **Facebook/Zalo**.
   - Tệp khách mặc định: Cân bằng giữa yếu tố an cư và giữ tiền/tăng giá.

## Quy trình thực hiện chuẩn (Step-by-Step Workflow)

1. **Kiểm tra tính trung thực & Pháp lý thông tin:**
   - Loại bỏ các từ ngữ cam kết lợi nhuận vô căn cứ (*"cam kết lời 100%"*, *"chắc chắn X2"*) hoặc thông tin pháp lý mập mờ (*"sổ chung" nhưng lại viết thành "sổ riêng"*).
   - Chuẩn hóa thuật ngữ: phân biệt rõ Sổ hồng riêng, Sổ đỏ, Hợp đồng mua bán (HĐMB), đất thổ cư vs đất nông nghiệp, và cảnh báo rủi ro nếu giao dịch bằng Vi bằng hoặc giấy tay.
   - Không dùng từ ngữ tuyệt đối hóa sai quy định quảng cáo (*"duy nhất"*, *"rẻ nhất thị trường"*) nếu không có căn cứ đối chiếu.
2. **Tối ưu Tiêu đề (Hook) theo từng nền tảng:**
   - **Batdongsan.com.vn / Chợ Tốt:** Chứa từ khóa tìm kiếm chính (`Loại hình + Khu vực + Diện tích/Mặt tiền + Pháp lý + Giá nổi bật`). Độ dài tối ưu 60-90 ký tự.
   - **Facebook / Zalo:** Đánh vào nỗi đau hoặc khao khát của người mua (ví dụ: *Hẻm xe hơi quay đầu, dọn vào ở ngay, giá hiếm khu vực...*).
3. **Cấu trúc hóa nội dung tin đăng (AIDA bất động sản):**
   - **Mở đầu (Attention):** Điểm đắt giá nhất của bất động sản (vị trí, giá tốt hơn thị trường, pháp lý sạch).
   - **Thông số (Interest):** Trình bày dạng gạch đầu dòng rõ ràng (Diện tích, Kết cấu, Hướng, Pháp lý, Giá) để khách đọc lướt trong 5 giây.
   - **Tiện ích & Tiềm năng (Desire):** Tiện ích bán kính 500m-2km (trường học, bệnh viện, siêu thị, metro/vành đai) và động lực tăng giá thực tế.
   - **Kêu gọi hành động (Action):** Lời mời xem nhà thực tế, cam kết thông tin thật, số điện thoại/Zalo liên hệ.
4. **Xây dựng Tài liệu dự án & Kịch bản tư vấn (nếu yêu cầu):**
   - **Sales Kit / Brochure:** Chia theo các khối: Tổng quan dự án → Vị trí kết nối → Mặt bằng & Thiết kế → Tiện ích nội/ngoại khu → Chính sách bán hàng & Tiến độ thanh toán.
   - **Kịch bản tư vấn:** Tách riêng luận điểm cho **Khách ở thực** (an ninh, trường học, phí quản lý, ánh sáng, công năng) và **Khách đầu tư** (tỷ suất cho thuê, đòn bẩy lãi suất, thanh khoản, hạ tầng sắp triển khai).
5. **Tối ưu phân phối đa kênh (Multi-channel Adaptation):**
   - **Batdongsan.com.vn / Chợ Tốt:** Ưu tiên từ khóa địa danh hành chính + thông số chuẩn, hạn chế icon lòe loẹt để tránh bị đánh giá spam tin.
   - **Facebook / Group cư dân:** Mở đầu bằng 2 dòng gây tò mò (trước nút "Xem thêm"), kể câu chuyện thực tế về căn nhà/chủ nhà và đính kèm gợi ý bộ 4-6 góc ảnh cần chụp (mặt tiền, phòng khách, bếp, sổ hồng che thông tin nhạy cảm).

## Quy tắc xử lý tình huống nhạy cảm (Real Estate Guardrails)

- **Chưa hoàn công hoặc dính quy hoạch một phần:** Ghi nhận trung thực tình trạng thực tế và hướng dẫn môi giới tư vấn rõ cho khách trước khi đặt cọc.
- **Khách hỏi giá thấp hơn thị trường (nghi vấn tin ảo/câu khách):** Không tạo tin "giá ảo" thấp bất thường; nếu chủ nhà cần bán gấp, giải thích rõ lý do hợp lý (chuyển công tác, cơ cấu tài chính) để tạo độ tin cậy.
- **So sánh nhanh góc nhìn tư vấn (Ở thực vs Đầu tư):**
  - **Khách mua ở thực:** Quan tâm môi trường sống, hàng xóm, tiếng ồn, khoảng cách tới trường học/bệnh viện, chi phí sinh hoạt/phí quản lý hàng tháng và phong thủy hướng nhà.
  - **Khách đầu tư dòng tiền:** Quan tâm tỷ suất cho thuê ròng (%/năm), tỷ lệ lấp đầy khu vực, chi phí sửa chữa/nội thất ban đầu và nhóm khách thuê mục tiêu.
  - **Khách đầu tư lãi vốn:** Quan tâm đơn giá/m² so với mặt bằng chung, quy hoạch hạ tầng giao thông (Vành đai, Metro, cầu mới) trong 1-3 năm tới và tính thanh khoản khi ra hàng.
- **Lưu ý bảo mật thông tin sổ đỏ:** Khi gợi ý môi giới đăng ảnh sổ hồng/sổ đỏ lên mạng xã hội, luôn nhắc che số thửa, số tờ bản đồ hoặc thông tin CCCD của chủ nhà bằng watermark.
- **Checklist chuẩn bị nội dung trước khi đăng tin:**
  - Kiểm tra đối chiếu diện tích đất vs diện tích sàn xây dựng trên sổ thực tế để tránh ghi nhầm khiến khách mất thiện cảm khi đi xem nhà.
  - Xác định rõ giá bán đã bao gồm nội thất (dính tường hay toàn bộ nội thất rời) và bên nào chịu thuế phí sang tên công chứng.
  - Đề xuất 3 khung giờ vàng đăng bài trên hội nhóm Facebook (07:30-08:30, 11:30-13:00, 20:00-21:30) để tối đa lượng tương tác tự nhiên.
  - Chuẩn bị sẵn câu trả lời ngắn gọn khi khách nhắn tin hỏi địa chỉ chính xác hoặc xin vị trí ghim bản đồ (Google Maps).
  - Nếu dự án đang mở bán theo đợt (Booking/Giỏ hàng mới), ghi rõ thời gian mở bán, số tiền giữ chỗ có hoàn lại và chính sách ưu đãi đặt chỗ sớm (Early Bird).
  - Đối với sản phẩm cho thuê, nêu rõ tiền cọc (thường 2 tháng), kỳ thanh toán, thời hạn hợp đồng tối thiểu và các chi phí vận hành (điện, nước, phí quản lý, gửi xe).
  - Kiểm tra kỹ quyền sử dụng tiện ích chung (hồ bơi, gym, chỗ đậu xe ô tô) đối với căn hộ chung cư để tư vấn chính xác cho khách thuê/mua ở thực.

## Cấu trúc đầu ra (Output Deliverable Blueprint)

Tùy theo yêu cầu của môi giới, đầu ra bao gồm các phần sau:

1. **Bộ 3 phương án Tiêu đề tin đăng** (1 chuẩn SEO sàn BĐS, 1 nhấn mạnh giá/thanh khoản, 1 nhấn mạnh phong cách sống).
2. **Bài viết Tin đăng hoàn chỉnh** theo từng kênh (Batdongsan.com.vn / Chợ Tốt / Facebook) với bảng thông số chuẩn hóa.
3. **Cấu trúc Sales Kit / Brochure dự án** (khi làm tài liệu dự án: tóm tắt 5 điểm bán hàng độc nhất - USP, bảng chính sách thanh toán).
4. **Kịch bản tư vấn & Xử lý từ chối** (so sánh góc nhìn Mua ở thực vs Đầu tư, kèm 2-3 câu trả lời mẫu khi khách chê giá cao hoặc lo ngại pháp lý).

## Tiêu chuẩn chất lượng & Kiểm chứng (Validation Checklist)

Trước khi hoàn tất, kiểm tra kỹ các tiêu chí sau và tham khảo mẫu tại [references/templates.md](./references/templates.md):

- [ ] **Pháp lý minh bạch:** Ghi đúng tình trạng sổ (Sổ hồng riêng / HĐMB / đang chờ sổ), không dùng từ ngữ gây hiểu nhầm hoặc thổi phồng sai quy định.
- [ ] **Thông số nhất quán:** Diện tích, số tầng, hướng, giá bán đồng nhất từ tiêu đề đến nội dung chi tiết.
- [ ] **Phân tách rõ chân dung khách:** Luận điểm tư vấn cho khách ở thực không bị trộn lẫn vô lý với khách lướt sóng/đầu tư dòng tiền.
- [ ] **Dễ đọc trên di động:** Chia đoạn ngắn, có biểu tượng/gạch đầu dòng hợp lý (không lạm dụng quá nhiều emoji gây rối mắt trên sàn BĐS).
- [ ] **Lời kêu gọi hành động (CTA) rõ ràng:** Có số điện thoại placeholder `[SĐT/Zalo]` và lý do thúc đẩy khách hẹn lịch xem nhà.
- [ ] **Không thiếu thông số chốt:** Đảm bảo có đủ 5 thông số khách hỏi đầu tiên (Vị trí - Diện tích - Kết cấu - Pháp lý - Giá).
