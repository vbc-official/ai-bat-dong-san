# AI Bất Động Sản

> **Mô tả:** Viết tin đăng và tạo tài liệu giới thiệu dự án
> **Đối tượng:** Môi giới bất động sản | **Nhóm:** Việt Nam | **Danh mục:** `Marketing, Writing, Made for Vietnam`

Viết tin đăng và tạo tài liệu giới thiệu dự án.

---

## Khi nào sử dụng

- Cần viết tin đăng bán hoặc cho thuê nhà phố, đất nền, căn hộ chung cư, biệt thự, shophouse lên Batdongsan.com.vn, Chợ Tốt, Zalo hoặc Facebook.
- Cần biên soạn nội dung Sales Kit, Brochure hoặc bài PR giới thiệu dự án bất động sản mới mở bán.
- Cần chuẩn bị kịch bản gọi điện (Telesales), tin nhắn chăm sóc hoặc tư vấn trực tiếp cho hai tệp khách khác nhau: **khách mua ở thực** và **khách đầu tư**.
- Cần rà soát lại tin đăng để tránh các lỗi từ khóa giật tít sai sự thật, vi phạm quy định pháp lý về quảng cáo bất động sản.

## Quy trình thực hiện

1. **Kiểm tra tính trung thực & Pháp lý thông tin:**
2. **Tối ưu Tiêu đề (Hook) theo từng nền tảng:**
3. **Cấu trúc hóa nội dung tin đăng (AIDA bất động sản):**
4. **Xây dựng Tài liệu dự án & Kịch bản tư vấn (nếu yêu cầu):**
5. **Tối ưu phân phối đa kênh (Multi-channel Adaptation):**

## Tài liệu bên trong

- [skills/ai-bat-dong-san/SKILL.md](./skills/ai-bat-dong-san/SKILL.md) - Tài liệu hướng dẫn vận hành, Smart Defaults, cấu trúc đầu ra và tiêu chuẩn kiểm tra.
- [skills/ai-bat-dong-san/references/templates.md](./skills/ai-bat-dong-san/references/templates.md) - Biểu mẫu và ví dụ thực tế sẵn sàng áp dụng.

---

## Hướng dẫn cài đặt

```bash
git clone https://github.com/vbc-official/ai-bat-dong-san.git
```

### Antigravity (Dạng Plugin)
Chép thư mục `ai-bat-dong-san/` vào thư mục plugins:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-bat-dong-san\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-bat-dong-san/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Dạng Skill độc lập)
Chép thư mục `skills/ai-bat-dong-san/` vào `~/.gemini/config/skills/`, `~/.claude/skills/`, hoặc `.agents/skills/` trong dự án của bạn.

---

## Chức năng Cốt lõi

1. **Thực thi AI có cấu trúc:** Nạp toàn bộ quy trình vận hành trong `skills/ai-bat-dong-san/SKILL.md` và biểu mẫu chuẩn tại `skills/ai-bat-dong-san/references/templates.md`.
2. **Kiểm tra dữ liệu đầu vào:** Xác thực các trường ngữ cảnh bắt buộc (`goal`, `context`, `audience`, `outputFormat`) trước khi thực thi.

### Câu lệnh mẫu
- *"Cần viết tin đăng bán hoặc cho thuê nhà phố, đất nền, căn hộ chung cư, biệt thự, shophouse lên Batdongsan.com.vn, Chợ Tốt, Zalo hoặc Facebook"*
- *"Cần biên soạn nội dung Sales Kit, Brochure hoặc bài PR giới thiệu dự án bất động sản mới mở bán"*
- *"Cần chuẩn bị kịch bản gọi điện (Telesales), tin nhắn chăm sóc hoặc tư vấn trực tiếp cho hai tệp khách khác nhau: khách mua ở thực và khách đầu tư"*

---

## Giấy phép

Phát hành theo giấy phép **[MIT License](./LICENSE)** - Bản quyền (c) 2026 Công ty TNHH Phát triển Cộng đồng Doanh nghiệp Việt Nam (VBC).
Xuất bản bởi [Công ty TNHH Phát triển Cộng đồng Doanh nghiệp Việt Nam (VBC)](https://github.com/vbc-official).
