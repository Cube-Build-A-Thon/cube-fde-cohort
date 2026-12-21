# Data

You make your own synthetic seller data with the course's data generator, then keep it **out of this repository**. `.gitignore` keeps every data file out of Git, and the check in CI fails if one gets committed. Nothing in the data is real.

## Make it

1. Get the generator from the course's generator repository, at the release the course names (currently `v1.0.0`). It holds the generator only, no data:

   ```sh
   git clone https://github.com/Cube-Build-A-Thon/cube-fde-cohort-data.git
   cd cube-fde-cohort-data
   git checkout v1.0.0
   python seller/generate.py --seed 12345 --out data      # use python3 on macOS or Linux
   ```

2. Pick your own seed (any whole number) instead of `12345`. The same seed and version always give the same files, and your seed is yours, so your data and your answers differ from a classmate's. Do not edit the generator.
3. The generator's `seller/README.md` says what each table holds, its grain, keys and columns, the time zone and currency, and how to load it into DuckDB with money as `DECIMAL`.

## Upload it

Create a separate **private** GitHub repository that holds only your data, for example `fde-data`. Push the generated files there, and share it with the same people who can see this repository (your reviewer).

Why a separate repository: this one must never hold data, and the S03 check fails a history that does.

## Record it here

Fill in these three lines and commit this file:

- Seed used: `<your seed>`
- Generator version: `<the tag you checked out, for example v1.0.0>` (`python seller/generate.py --version` prints it)
- Data repository: `<https://github.com/your-username/fde-data>`

The seed and the version together let the course team regenerate your data exactly.

## Do not

- Commit data files, exports or a `.duckdb` file to this repository.
- Edit the generated files. Copy a table into your own work if you need to change it.
- Add real customer, employer or personal data.

If something in the generator or a brief looks wrong, open an issue using the `finding` template on the course repository.
