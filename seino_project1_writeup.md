# Incoterms & Modal Split Analysis
## Seino International Transport Canada -- Project 1
**Application #350 | Chart Type E | Seed 1218**

---

### Overview

This project analyses the Incoterms distribution and FCA modal share trend across Seino International Transport Canada's freight portfolio over a 24-month period. Incoterms allocation directly determines risk transfer, insurance responsibility, and carrier selection authority -- making this analysis foundational for a Freight Forwarder / Import-Export Coordinator managing multi-modal trade lanes across Asia-Pacific and North American corridors.

---

### Methodology

Incoterms distribution was modelled using percentage shares reflecting realistic commercial freight patterns: FOB (30%), DAP (27%), FCA (24%), EXW (11%), CPT (5%), CIP (3%). The FCA share trend was modelled as a linear growth series from 12.9% to 22.0% over 24 months using `np.linspace` with seeded normal noise (`np.random.default_rng(1218)`, sigma=0.5), bounded 10.0%--26.0%, capturing the gradual shift toward carrier-nominated multimodal arrangements in international freight.

Visualisation used a dual-subplot layout: a pie chart for Incoterms distribution and a line chart for FCA share trend with annotated start and end values.

---

### Key Findings

**Incoterms Distribution**
- FOB: 30% -- dominant term, reflecting buyer-controlled ocean freight procurement for container imports
- DAP: 27% -- second-largest share, indicating substantial door-delivery trade where the seller retains freight responsibility to the Canadian destination
- FCA: 24% -- significant and growing; carrier-nominated multimodal term well-suited to Seino's LCL and FCL consolidation services
- EXW: 11% -- ex-works trade representing buyer-managed collection, common in direct factory procurement flows
- CPT: 5% -- carriage-paid-to terms for time-sensitive air or express freight lanes
- CIP: 3% -- carriage and insurance paid, niche usage for high-value cargo requiring bundled insurance coverage

**FCA Share Trend (24 Months)**
- Start M1: 12.9%
- End M24: 22.0%
- Net growth: +9.1 percentage points -- a 70.5% relative increase over the period
- The upward trend reflects the broader industry transition from buyer-controlled shipments (FOB) toward forwarder-managed multimodal solutions where Seino International Transport Canada's consolidation and customs coordination capabilities deliver maximum value

---

### Operational Relevance to Seino International Transport Canada

Seino International Transport Canada operates as a full-service freight forwarder with expertise in Japan-Canada trade lanes and broader Asia-Pacific multimodal corridors. The growth in FCA share from 12.9% to 22.0% directly aligns with Seino's competitive advantage: when freight is moved under FCA terms, the named carrier is typically the forwarder's nominated partner, giving Seino full control of the logistics chain from origin warehouse to Canadian destination.

For a Freight Forwarder / Import-Export Coordinator, understanding Incoterms allocation patterns enables targeted client advisory -- helping importers migrate from FOB (where they lose control of ocean freight) to FCA (where Seino can negotiate consolidated LCL or FCL rates on their behalf), improving both cost efficiency and shipment visibility.

---

### Technical Notes

- Language: Python 3 (NumPy, Matplotlib)
- Seed: `np.random.default_rng(1218)`
- Chart type: Dual subplot -- pie chart (Incoterms distribution) + line chart (FCA trend)
- Output: `chart_p1.png` at 150 DPI, figsize (11.5, 4)
- Colour scheme: NAVY/TEAL/AMBER/RED/SLATE/#78909C pie segments, AMBER (#FF8F00) FCA trend line
