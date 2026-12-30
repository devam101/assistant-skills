---
name: d-expenses-manager
description: "Enter and correct expenses, reconcile statement debits, and prepare a monthly dashboard."
---

# Expenses Manager

Use on authorized personal finance inputs. Keep source records and outputs in the user's private context.

## Configure privately

Provide the tracker and sheet mappings, category validation, currency, time zone, payment methods, date-window and amount-tolerance rules, and approved output and delivery targets. Use a stable row key where available. Validate live column headers, formula boundaries, and validations before changing a sheet.

## Entry and correction

Normalize date, description, amount, method, and category. Identify possible duplicates by date, amount, and descriptor. Ask about material ambiguities and respect existing category options. For corrections, locate the exact row, show the intended change, then reread the authorized result. Preserve formulas, sorting, totals, and other entries.

## Reconciliation

1. Review each distinct statement debit, covering duplicates, refunds, and credits separately. Compare with both personal entries and the external debit ledger. Prefer exact matches, then a configured posting/date or fee tolerance with supporting descriptor evidence.
2. Keep a one-to-one transaction match unless a justified split adds to the posted amount. Record every component and its category so it can be reviewed. Preserve unmatched debits with blank or neutral labels. Avoid inferring reimbursement or ownership from a merchant alone.
3. Reconcile counts and totals and show unmatched, uncertain, and split cases separately. Before an authorized ledger write, confirm month boundaries and the affected rows. Read back the changes and preserve unresolved cases for review.

## Monthly dashboard

Build from verified in-scope tracker data. Show observed totals, category breakdown, and the comparison period when supplied. Separate personal, external, and incomplete data. If a source or connector is unavailable, deliver a draft table and list gaps. Send only after the recipient, attachment or private link, and request are verified.

The [synthetic example](references/reconciliation.example.md) demonstrates a split and an unmatched debit.
