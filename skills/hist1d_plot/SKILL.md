---
name: hist1d_plot
description: Create a 1D histogram using chroptiks.hist1d.plot and save it to a file.
  Accepts data as a JSON array and plotting kwargs as a JSON object.
---

# hist1d_plot

Create a 1D histogram using chroptiks.hist1d.plot and save it to a file. Accepts data as a JSON array and plotting kwargs as a JSON object.

## Inputs

- `data_json` (default: `'[]'`)
- `kwargs_json` (default: `'{}'`)
- `output_path` (default: `'hist1d.png'`)

## Steps

- `plot_hist1d` → [`plot_hist1d.py`](./plot_hist1d.py)

## Usage

```
/run_jinx jinx_ref=hist1d_plot input_values={"data_json": "[]", "kwargs_json": "{}", "output_path": "hist1d.png"}
```
