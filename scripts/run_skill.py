#!/usr/bin/env python3
"""Python CLI runner for ai-bat-dong-san."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    return {field: "" for field in SKILL_SPEC["requiredFields"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    missing: List[str] = []
    present: List[str] = []
    for field in SKILL_SPEC["requiredFields"]:
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    return {"slug": SKILL_SPEC["slug"], "ready": len(missing) == 0, "present": present, "missing": missing}


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    args = parser.parse_args()
    if args.template:
        Path(args.template).write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    if args.validate:
        report = validate_payload(json.loads(Path(args.validate).read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    print(json.dumps({"slug": SKILL_SPEC["slug"], "title": SKILL_SPEC["title"], "fields": SKILL_SPEC["requiredFields"]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
