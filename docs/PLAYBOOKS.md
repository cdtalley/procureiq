# Category Manager Playbooks

Short operating guides to embed ProcureIQ into weekly/monthly rhythms.

Tabs below match the Streamlit product (`dashboard/app.py`): **Executive Summary**, **Category Drill-down**, **Price Variance / Leakage**, **Ask ProcureIQ**.

---

## Playbook A — Weekly compliance huddle (20 min)

1. Open **Executive Summary** → note maverick and rate-leakage deltas MoM.
2. Open **Category Drill-down** → filter Indirect first (usually higher maverick).
3. Export top off-contract / maverick suppliers → assign owners.
4. Action standard: move next requisition to preferred catalog / contract.

**Success metric:** +2–3 pts contract compliance in 2 quarters.

---

## Playbook B — Rate leakage deep dive (45 min)

1. Open **Price Variance / Leakage** → review flagged rows (>5% variance).
2. Cross-check **Executive Summary** TCO table for suppliers with high risk/quality add-ons.
3. Rank suppliers by leakage amount.
4. Validate sample invoices: paid price vs contract rate card.
5. Split root causes: system price not updated / freights rolled in / wrong UOM / true market move.
6. Feed confirmed leakage into negotiation agenda.

**Success metric:** Recover ≥30% of positive rate leakage within 2 renewal cycles.

---

## Playbook B2 — PVM Finance narrative (30 min)

1. Open **Executive Summary** → Price–Volume–Mix (latest month) bridge.
2. Drill top categories where `|price_effect|` dominates (commercial problem) vs volume (demand) vs mix (assortment).
3. Align story with Finance before category operating review — same MoM spend Δ, partitioned levers.

**Success metric:** Category leads cite PVM levers in monthly review without analyst rework.

---

## Playbook C — Should-cost challenge (Strategic Sourcing)

Requires the optional DuckDB lakehouse path (`python run_all.py`, then `streamlit run src/dashboard/app.py`).

1. Sort categories by `should_cost_gap`.
2. Compare engineering model confidence vs spend concentration.
3. For high gap + high confidence → RFx or redesign.
4. For high gap + low confidence → refresh should-cost inputs (commodity indices).

---

## Playbook D — Supplier risk review

Requires the optional DuckDB lakehouse path (`python run_all.py`).

1. Scatter: risk score vs spend.
2. Prioritize **High risk + High spend**.
3. Dual-source plan for concentration risk; QBRs for operational risk; commercial cleanup for leakage-driven risk.

---

## Playbook E — Ask before you ticket

Before opening an analytics ticket, try **Ask ProcureIQ**:

- “What is contract compliance?”
- “Where is rate leakage highest?”
- “Which suppliers have the highest TCO?”

If the semantic answer isn’t enough, escalate with the SQL the tool already generated — cuts analyst back-and-forth.
