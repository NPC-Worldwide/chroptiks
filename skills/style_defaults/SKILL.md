---
name: style_defaults
description: Apply the bundled chroptiks matplotlib style and return a summary of
  active rc settings. Useful when an agent wants to reset or inspect the plotting
  style.
---

# style_defaults

Apply the bundled chroptiks matplotlib style and return a summary of active rc settings. Useful when an agent wants to reset or inspect the plotting style.

## Inputs

- `report` (default: `'False'`)

## Steps

- `apply_style` → [`apply_style.py`](./apply_style.py)

## Usage

```
/run_jinx jinx_ref=style_defaults input_values={"report": "False"}
```
