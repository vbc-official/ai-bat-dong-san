# AI Bất Động Sản

> **EN:** Write real estate listings and project sales kits | **VI:** Viết tin đăng và tạo tài liệu giới thiệu dự án
> **Target Users / Đối tượng:** Real Estate Agents / Môi giới bất động sản | **Group:** Việt Nam | **Categories:** `Marketing, Writing, Made for Vietnam`

Write real estate listings and project sales kits. Viết tin đăng và tạo tài liệu giới thiệu dự án.

---

## When to Use / Khi nào sử dụng

- Cần viết tin đăng bán hoặc cho thuê nhà phố, đất nền, căn hộ chung cư, biệt thự, shophouse lên Batdongsan.com.vn, Chợ Tốt, Zalo hoặc Facebook.
- Cần biên soạn nội dung Sales Kit, Brochure hoặc bài PR giới thiệu dự án bất động sản mới mở bán.
- Cần chuẩn bị kịch bản gọi điện (Telesales), tin nhắn chăm sóc hoặc tư vấn trực tiếp cho hai tệp khách khác nhau: **khách mua ở thực** và **khách đầu tư**.
- Cần rà soát lại tin đăng để tránh các lỗi từ khóa giật tít sai sự thật, vi phạm quy định pháp lý về quảng cáo bất động sản.

## Workflow / Quy trình thực hiện

1. **Kiểm tra tính trung thực & Pháp lý thông tin:**
2. **Tối ưu Tiêu đề (Hook) theo từng nền tảng:**
3. **Cấu trúc hóa nội dung tin đăng (AIDA bất động sản):**
4. **Xây dựng Tài liệu dự án & Kịch bản tư vấn (nếu yêu cầu):**
5. **Tối ưu phân phối đa kênh (Multi-channel Adaptation):**

## Inside This Skill / Tài liệu bên trong

- [skills/ai-bat-dong-san/SKILL.md](./skills/ai-bat-dong-san/SKILL.md) - Operating manual, Smart Defaults, output blueprint, and validation checklist.
- [skills/ai-bat-dong-san/references/templates.md](./skills/ai-bat-dong-san/references/templates.md) - Copy-ready English & Vietnamese templates and worked examples.

---

## Installation / Cài đặt

```bash
git clone https://github.com/vbc-official/ai-bat-dong-san.git
```

### Antigravity (Plugin)
Copy `ai-bat-dong-san/` into your plugins directory / Chép thư mục `ai-bat-dong-san/` vào:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-bat-dong-san\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-bat-dong-san/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Standalone Skill)
Copy `skills/ai-bat-dong-san/` into `~/.gemini/config/skills/`, `~/.claude/skills/`, or `.agents/skills/` in your project.

---

## Core Capabilities & Functional Overview / Chức năng Cốt lõi

1. **Structured AI Execution:** Loads the full operating manual in `skills/ai-bat-dong-san/SKILL.md` and bilingual templates in `skills/ai-bat-dong-san/references/templates.md`.
2. **Input Schema Validation:** Validates required context fields (`goal`, `context`, `audience`, `outputFormat`) before execution.
3. **5-Language CLI Tooling (`scripts/`):** Ships ready-to-run utilities in **Python, TypeScript, JavaScript, Shell, and PowerShell**.

### Sample Prompts / Câu lệnh mẫu
- *"Cần viết tin đăng bán hoặc cho thuê nhà phố, đất nền, căn hộ chung cư, biệt thự, shophouse lên Batdongsan.com.vn, Chợ Tốt, Zalo hoặc Facebook"*
- *"Cần biên soạn nội dung Sales Kit, Brochure hoặc bài PR giới thiệu dự án bất động sản mới mở bán"*
- *"Cần chuẩn bị kịch bản gọi điện (Telesales), tin nhắn chăm sóc hoặc tư vấn trực tiếp cho hai tệp khách khác nhau: khách mua ở thực và khách đầu tư"*

## Multi-Language CLI Runners (`scripts/`)

| Language | File | Sample Commands |
| :--- | :--- | :--- |
| **Python** | `scripts/run_skill.py` | `python scripts/run_skill.py --template input.json` / `--validate input.json` |
| **TypeScript** | `scripts/skill_runner.ts` | `node scripts/skill_runner.ts --validate input.json` |
| **JavaScript** | `scripts/validate_skill.js` | `node scripts/validate_skill.js --template input.json` |
| **Shell (Bash)** | `scripts/quickstart.sh` | `bash scripts/quickstart.sh --info` |
| **PowerShell** | `scripts/Invoke-Skill.ps1` | `pwsh -File scripts/Invoke-Skill.ps1 -Mode Info` |

---

## License / Giấy phép

Released under the **[MIT License](./LICENSE)** - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
Published by [Vietnam Enterprise Community Development Co., Ltd. (VBC)](https://github.com/vbc-official).
