# Data

The synthetic seller dataset for MB1 lives in this folder **on your machine only**. `.gitignore` keeps every data file out of Git, and the check in CI fails if one gets committed. Nothing in the dataset is real.

## Get it

```sh
python scripts/fetch_data.py
```

The script reads `data/manifest.json`, downloads each file, and checks its SHA-256 so everyone works on identical data. To fetch again: `python scripts/fetch_data.py --force`.

Where the files are hosted is set by the course team in `data/manifest.json`. Until it is filled in, the script says so and stops.

## What is in it

See `DATA-DICTIONARY.md` after you fetch the data. The seven tables are `orders`, `order_items`, `listings`, `inventory`, `returns`, `ad_spend` and `settlements`.

## Do not

- Commit data files, exports or a `.duckdb` file.
- Edit the downloaded files. Copy a table into your own work if you need to change it.
- Add real customer, employer or personal data.

If a file looks wrong, open an issue using the `finding` template on the course repository.
