# Gracefully Deprecating Legacy Features Without Breaking Trust (Kế hoạch ngừng hỗ trợ (Sunset) tính năng cũ êm đẹp không làm mất niềm tin)

> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-feature-sunset-deprecation-plan` | **License:** MIT

- **EN:** Plans and executes low-friction feature deprecations and legacy sunsets using usage impact audits, migration paths, phased communication timelines, and safe shutdown verification.
- **VI:** **Kế hoạch ngừng hỗ trợ (Sunset) tính năng cũ êm đẹp không làm mất niềm tin** - Lập kế hoạch và thực thi việc khai tử tính năng cũ ít ma sát nhờ kiểm toán mức độ sử dụng, cung cấp lộ trình chuyển đổi, truyền thông theo từng giai đoạn và xác minh tắt hệ thống an toàn.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Gracefully Deprecating Legacy Features Without Breaking Trust** (**Kế hoạch ngừng hỗ trợ (Sunset) tính năng cũ êm đẹp không làm mất niềm tin**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Retiring a low-usage legacy feature, old UI workflow, or deprecated API version that slows engineering velocity.
- Consolidating duplicate capabilities after a product redesign or acquisition.
- Sunsetting an unprofitable add-on or integration with minimal customer disruption.
- Establishing a predictable deprecation policy for enterprise or developer customers.

**Sample Prompts (EN / VI):**
- *"Use `pmg-feature-sunset-deprecation-plan` to execute Gracefully Deprecating Legacy Features Without Breaking Trust for my current project."*
- *"Áp dụng skill `pmg-feature-sunset-deprecation-plan` (Kế hoạch ngừng hỗ trợ (Sunset) tính năng cũ êm đẹp không làm mất niềm tin) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Gracefully Deprecating Legacy Features Without Breaking Trust."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Lead with empathy and transparency: explain why the change is happening and what better path replaces it.
- Never pull the plug silently; provide clear migration guides, automated tools where possible, and generous notice windows.
- Audit true usage and revenue exposure before announcing so high-value edge cases are handled proactively.
- Sequence shutdown in reversible stages (Hide for New Users -> Warn Active Users -> Read-Only/Soft Disable -> Hard Delete).

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Feature & Maintenance Cost** | What is being sunset, why it is costly or obsolete, and what replaces it (if anything). |
| **Active Usage & Revenue Exposure** | Count of active accounts/users in the last 90 days, API call volume, and total ARR tied to those accounts. |
| **Contractual / SLA Commitments** | Enterprise contract terms, API deprecation policies, or compliance data-retention obligations. |
| **Target Sunset Date** | Desired end-of-life (EOL) date and engineering cleanup timeline. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Feature & Maintenance Cost": "<What is being sunset, why it is costly or obsole>",
  "Active Usage & Revenue Exposure": "<Count of active accounts/users in the last 90 da>",
  "Contractual / SLA Commitments": "<Enterprise contract terms, API deprecation polic>",
  "Target Sunset Date": "<Desired end-of-life (EOL) date and engineering c>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Audit Usage, Revenue, and Edge Dependencies
  - Pull 90-day usage telemetry segmented by plan tier, ARR, and frequency (daily critical vs. accidental clicks).
  - Identify any automated webhooks, API integrations, or exported reports that will break on shutdown.

### Step 2: Design the Migration Path and Support Plan
  - Document step-by-step migration instructions from old workflow to new replacement (or clean data export if no replacement).
  - Assign high-touch Customer Success outreach for top-ARR affected accounts before any mass email.

### Step 3: Set Phased Timeline and Notice Windows
  - Phase 1: Stop onboarding new users (hide from new accounts immediately). Phase 2: Announce deprecation with clear EOL date.
  - Phase 3: In-app countdown banners and deprecation headers. Phase 4: Soft disable (feature-flagged off, reversible for 14 days). Phase 5: Hard code/data removal.

### Step 4: Execute Multi-Channel Communications
  - Send targeted emails to actual active users and account admins (avoid spamming unaffected users).
  - Add contextual in-app banners directly inside the legacy feature linking to the migration guide.

### Step 5: Soft-Disable, Monitor, and Clean Up
  - Flip the kill-switch flag at EOL while keeping a 14-day emergency rollback window for missed critical workflows.
  - After zero escalations, remove dead code, database tables, and docs, and publish a closing note.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Notice Window Standard: Minimum 30 days notice for low-impact UI features; 90 to 180 days for paid workflows or public APIs.
- High-Touch Threshold: Any affected account representing > 1% of ARR or > $10k/yr gets personal CS/AM outreach 2 weeks before mass comms.
- Soft-Disable Buffer: Always run a 14-day feature-flagged soft disable before irreversible data or schema deletion.
- Data Export Guarantee: Users must always be able to export their historical data before hard shutdown.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Judging usage by total clicks without checking whether a single $100k enterprise customer relies on it for month-end close.
- [!] Sending generic 'We're sunsetting X' emails without explaining the replacement or migration steps.
- [!] Deleting backend code on day 1 without a soft-disable buffer, turning a missed dependency into a Sev-1 outage.
- [!] Forgetting to remove dead documentation and help articles, confusing new users.

### Verification Checklist
- [ ] 90-day usage and ARR exposure audit of affected accounts.
- [ ] Step-by-step customer migration guide and data export path.
- [ ] Phased deprecation timeline (Hide -> Announce -> Warn -> Soft Disable -> Hard Delete).
- [ ] Targeted email, in-app banner, and CS outreach scripts.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pmg-feature-sunset-deprecation-plan.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pmg-feature-sunset-deprecation-plan` (Windows) or `~/.gemini/config/plugins/pmg-feature-sunset-deprecation-plan` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pmg-feature-sunset-deprecation-plan/` into `.agents/skills/pmg-feature-sunset-deprecation-plan` or `.claude/skills/pmg-feature-sunset-deprecation-plan`.

### Repository Layout / Cấu trúc tệp
```text
pmg-feature-sunset-deprecation-plan/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pmg-feature-sunset-deprecation-plan/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
