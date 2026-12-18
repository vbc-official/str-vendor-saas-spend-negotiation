---
name: str-vendor-saas-spend-negotiation
description: >-
  Use when: Reducing non-headcount OpEx rapidly during budget tightening or runway extension. Systematically audits SaaS, cloud, and vendor spend to eliminate zombie seats, consolidate overlapping tools, and negotiate 15-35% renewal discounts before auto-renewal deadlines. Produces: Master SaaS & Vendor Spend Inventory ranked by annual cost. | Kích hoạt khi cần: Kiểm toán chi phí phần mềm SaaS và đàm phán gia hạn nhà cung cấp - Rà soát hệ thống các khoản chi SaaS, hạ tầng đám mây và nhà cung cấp để cắt bỏ tài khoản dư thừa, gộp công cụ trùng lặp và đàm phán giảm 15-35% chi phí trước hạn tự động gia hạn..
---

# Auditing Software Subscriptions and Negotiating Vendor Renewals (Kiểm toán chi phí phần mềm SaaS và đàm phán gia hạn nhà cung cấp)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-vendor-saas-spend-negotiation`
> **VI Summary:** Rà soát hệ thống các khoản chi SaaS, hạ tầng đám mây và nhà cung cấp để cắt bỏ tài khoản dư thừa, gộp công cụ trùng lặp và đàm phán giảm 15-35% chi phí trước hạn tự động gia hạn.

## 1. When to Use / Khi nào kích hoạt
- Reducing non-headcount OpEx rapidly during budget tightening or runway extension.
- Preparing 60-90 days ahead of major annual SaaS, CRM, or cloud infrastructure renewals.
- Eliminating shadow IT and duplicate subscriptions across growing teams.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Start renewal negotiations 60-90 days before the contractual opt-out window closes.
- Eliminate unused licenses and downgrade over-provisioned tiers before negotiating unit price.
- Trade multi-year flexibility, case studies, or upfront timing only for hard price caps and exit clauses.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Credit Card & AP Ledger** | Trailing 12 months of all software, cloud, and recurring vendor charges. |
| **Contract & Renewal Dates** | MSA/Order Form end dates, auto-renewal notice periods (30/60/90 days), and uplift caps. |
| **Seat Utilization Logs** | SSO/Okta or admin console last-login data showing active vs dormant seats. |
| **Alternative Quotes** | Benchmark pricing or competing vendor quotes for top 10 spend items. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Build Complete Vendor Spend Inventory
  - Export all corporate card, ACH, and invoice payments to catch shadow SaaS outside the main AP ledger.
  - Rank vendors by annualized spend and flag the top 20% driving 80% of total cost.

### Step 2: Audit Seat Utilization and Redundancy
  - Pull 90-day login activity for every seat-based tool and reclaim licenses with zero recent usage.
  - Identify overlapping tools (e.g., multiple project trackers, form builders, or AI seats) for consolidation.

### Step 3: Calendar Auto-Renewal Opt-Out Deadlines
  - Log every contract's notice deadline and send non-renewal/renegotiation notice immediately to preserve leverage.
  - Assign a single internal owner per vendor responsible for renewal sign-off.

### Step 4: Execute Structured Renewal Negotiation
  - Request a right-sized seat count, removal of auto-uplift clauses (e.g., 7-10% annual escalators), and 15-30% discount.
  - Present credible competitive alternatives and align timing with the vendor's quarter-end close.

### Step 5: Track Realized Savings and Governance
  - Document annualized cash savings (eliminated + renegotiated) against baseline spend.
  - Require CFO/finance pre-approval and virtual single-vendor cards for all new subscriptions.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Annualized Savings = (Prior Annual Run-Rate - New Contract Annual Run-Rate) + Reclaimed Unused Seats Value.
- Send written notice >= 15 days BEFORE the contractual opt-out deadline (typically 30-60 days pre-renewal).
- Never accept uncapped annual renewal uplifts; cap increases at <= 3-5% or CPI.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Missing a 60-day auto-renewal notice window and getting locked into another year at a 10% price hike.
- [!] Negotiating a 10% unit discount while still paying for 40% unused zombie seats.
- [!] Signing a 3-year lock-in for a startup tool whose headcount or workflow needs may shrink.

### Verification Checklist
- [ ] Master SaaS & Vendor Spend Inventory ranked by annual cost
- [ ] Seat utilization and tool consolidation savings worksheet
- [ ] Renewal calendar with 60/90-day opt-out alert dates
- [ ] Vendor negotiation playbook and realized savings tracker
