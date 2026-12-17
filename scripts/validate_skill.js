#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const SKILL_SPEC = {
  "slug": "ai-bat-dong-san",
  "title": "AI Bất Động Sản - Write real estate listings and project sales kits | Viết tin đăng và tạo tài liệu giới thiệu dự án",
  "description": "Write real estate listings and project sales kits. Viết tin đăng và tạo tài liệu giới thiệu dự án. Target: Real Estate Agents / Môi giới bất động sản.",
  "prompts": [
    "Cần viết tin đăng bán hoặc cho thuê nhà phố, đất nền, căn hộ chung cư, biệt thự, shophouse lên Batdongsan.com.vn, Chợ Tốt, Zalo hoặc Facebook",
    "Cần biên soạn nội dung Sales Kit, Brochure hoặc bài PR giới thiệu dự án bất động sản mới mở bán",
    "Cần chuẩn bị kịch bản gọi điện (Telesales), tin nhắn chăm sóc hoặc tư vấn trực tiếp cho hai tệp khách khác nhau: khách mua ở thực và khách đầu tư"
  ],
  "requiredFields": [
    "goal",
    "context",
    "audience",
    "outputFormat"
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const f of SKILL_SPEC.requiredFields) tpl[f] = "";
  return tpl;
}

function validateInput(payload) {
  const missing = SKILL_SPEC.requiredFields.filter((f) => payload[f] === undefined || payload[f] === null || String(payload[f]).trim() === "");
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, missing };
}

function printPrompts() {
  SKILL_SPEC.prompts.forEach((p, i) => console.log(`${i + 1}. ${p}`));
}

if (require.main === module) {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    fs.writeFileSync(path.resolve(args[tplIdx + 1]), JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
  } else {
    console.log(JSON.stringify({ slug: SKILL_SPEC.slug, title: SKILL_SPEC.title, fields: SKILL_SPEC.requiredFields }, null, 2));
  }
}
module.exports = { SKILL_SPEC, buildTemplate, validateInput };
