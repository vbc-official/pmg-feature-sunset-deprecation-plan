---
name: pmg-feature-sunset-deprecation-plan
description: >-
  Use when: Retiring a low-usage legacy feature, old UI workflow, or deprecated API version that slows engineering velocity. Plans and executes low-friction feature deprecations and legacy sunsets using usage impact audits, migration paths, phased communication timelines, and safe shutdown verification. Produces: 90-day usage and ARR exposure audit of affected accounts. | Kích hoạt khi cần: Kế hoạch ngừng hỗ trợ (Sunset) tính năng cũ êm đẹp không làm mất niềm tin - Lập kế hoạch và thực thi việc khai tử tính năng cũ ít ma sát nhờ kiểm toán mức độ sử dụng, cung cấp lộ trình chuyển đổi, truyền thông theo từng giai đoạn và xác minh tắt hệ thống an toàn..
---

# Gracefully Deprecating Legacy Features Without Breaking Trust (Kế hoạch ngừng hỗ trợ (Sunset) tính năng cũ êm đẹp không làm mất niềm tin)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-feature-sunset-deprecation-plan`
> **VI Summary:** Lập kế hoạch và thực thi việc khai tử tính năng cũ ít ma sát nhờ kiểm toán mức độ sử dụng, cung cấp lộ trình chuyển đổi, truyền thông theo từng giai đoạn và xác minh tắt hệ thống an toàn.

## 1. When to Use / Khi nào kích hoạt
- Retiring a low-usage legacy feature, old UI workflow, or deprecated API version that slows engineering velocity.
- Consolidating duplicate capabilities after a product redesign or acquisition.
- Sunsetting an unprofitable add-on or integration with minimal customer disruption.
- Establishing a predictable deprecation policy for enterprise or developer customers.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Lead with empathy and transparency: explain why the change is happening and what better path replaces it.
- Never pull the plug silently; provide clear migration guides, automated tools where possible, and generous notice windows.
- Audit true usage and revenue exposure before announcing so high-value edge cases are handled proactively.
- Sequence shutdown in reversible stages (Hide for New Users -> Warn Active Users -> Read-Only/Soft Disable -> Hard Delete).

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Feature & Maintenance Cost** | What is being sunset, why it is costly or obsolete, and what replaces it (if anything). |
| **Active Usage & Revenue Exposure** | Count of active accounts/users in the last 90 days, API call volume, and total ARR tied to those accounts. |
| **Contractual / SLA Commitments** | Enterprise contract terms, API deprecation policies, or compliance data-retention obligations. |
| **Target Sunset Date** | Desired end-of-life (EOL) date and engineering cleanup timeline. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Notice Window Standard: Minimum 30 days notice for low-impact UI features; 90 to 180 days for paid workflows or public APIs.
- High-Touch Threshold: Any affected account representing > 1% of ARR or > $10k/yr gets personal CS/AM outreach 2 weeks before mass comms.
- Soft-Disable Buffer: Always run a 14-day feature-flagged soft disable before irreversible data or schema deletion.
- Data Export Guarantee: Users must always be able to export their historical data before hard shutdown.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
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
