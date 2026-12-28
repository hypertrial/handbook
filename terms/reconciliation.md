---
id: reconciliation
term: Reconciliation
family: data
see: [control-total, row-count-check, digest, data-completeness]
---
Definition: Comparison of two datasets, such as an upstream extract and a loaded table, by identity and content to find missing, extra and changed records.

Example: Matching the vendor's 12,480 invoice IDs to `invoices_loaded` on `invoice_id` finds 3 missing and 3 extra IDs, so the row count still reads 12,480 and only the match exposes the gap.
