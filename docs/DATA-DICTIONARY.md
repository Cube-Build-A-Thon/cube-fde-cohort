# Data dictionary: the seller dataset

All data is synthetic. The business is a made-up US marketplace seller of home goods: 48 listed SKUs, 12 months (1 Dec 2025 to 30 Nov 2026), reported in USD. A few orders come from a second marketplace and are in another currency. Money columns are decimal dollars in the file's own currency.

The business time zone is America/Los_Angeles. Timestamps in `orders.ordered_at` are UTC.

This page says what each column holds. It does not say what one row is, or how the tables join. Working that out is part of the build (S05).

| Table | Columns |
|---|---|
| `orders` | order_id, ordered_at (UTC), status (shipped, pending, cancelled), currency, marketplace, buyer_region |
| `order_items` | order_id, line_no, sku, quantity, unit_price |
| `listings` | sku, asin, title, category, price, unit_cost (landed cost per unit), referral_rate (marketplace fee as a share of price), fulfilment (FBA or FBM), fba_fee_per_unit, lead_time_days (days from reorder to stock arriving), weight_oz |
| `inventory` | snapshot_date, sku, units_on_hand |
| `returns` | return_id, order_id, line_no, sku, quantity, refund_amount, currency, return_date, reason, restockable |
| `ad_spend` | spend_date, campaign_id, sku, spend, clicks, impressions, attributed_sales |
| `settlements` | settlement_id, line_id, period_start, period_end, posted_at, line_type, order_id, line_no, sku, amount, currency |

`settlements.line_type` values: order_payment, referral_fee, fba_fee, refund, ad_charge, storage_fee, aged_inventory_fee, reserve_hold, reserve_release. Payments are positive, charges and refunds negative. Settlement periods are 14 days. The last open period is not in the file.

Some columns are empty on purpose in places. Some rows are wrong. Finding them, and saying what you did about each, is the task.

Definitions used in MB1 are in `briefs/MB1.md`.
