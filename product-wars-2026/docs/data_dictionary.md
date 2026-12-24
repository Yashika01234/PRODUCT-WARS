# Data dictionary
**facts.csv** (one fact per row): product_id (iphone, galaxy, pixel, vivo); attribute; value; unit;
status; source_id (joins sources.csv); note. A missing row means unavailable or not yet researched.

status: official = brand page; secondary = retailer, aggregator or press; conflicting = sources disagree.
launch_price = at India launch; list_price = current reported list; street_price = retail snapshot.

**sources.csv**: source_id, type, publisher, url, access_date.

**scores.csv**: prices (INR, base variant), 0-10 judgments, confidence, basis.
**ai_features.csv**, **review_signals.csv**, **swot.csv** (analyst view): one row per item, per phone.
