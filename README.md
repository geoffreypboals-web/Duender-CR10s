# Build manuals

> **This repo is a partial copy.** It holds only the top-level files of the
> manual folder (notes, figures, `build_pdf.py`, `make_frame_editions.py`,
> the CR10-S5 stock parts). The `editions/`, `images/` and `pdf/` folders and
> `../design/...` paths linked below are not here: they live in the
> Toolchanger-Research repo under `manual/` (and `design/`, `cad/`), where
> these links resolve.

Mobile-friendly, step-by-step ("Lego style") build manuals for the Duender family. Plan: [`design/manuals/PLAN.md`](../design/manuals/PLAN.md).


> **Non-commercial component:** the toolhead uses the **Sherpa Mini** (ANNEX non-commercial licence), and the designs build on GPL-2.0/GPL-3.0 projects. Personal builds are fine. Don't sell printers, kits or manuals made from this without reading [`NOTICE.md`](NOTICE.md).

| Edition | Printer | Status |
|---|---|---|
| [**C300-V3**](editions/c300-v3/README.md) | 2 × CR-10 V3 → 300 CoreXY, triple Z, MGN12H, MedusaHC-ready | Draft 2026-10-10 (from the human's CR10 manual + review findings). Not test-built |
| [**C400-S4**](editions/c400-s4/README.md) | CR-10 S4 (metal only) + new cut 2040/2020 → 400 CoreXY, 4Z, MGN12H, AC bed, MedusaHC-ready | Draft 2026-10-12 (schematic CAD). Not test-built |
| [**C500-S5**](editions/c500-s5/README.md) | CR-10 S5 (metal only) + new cut 2040/2020 → 500 CoreXY, 4Z, MGN12H, AC bed, MedusaHC-ready | Draft 2026-10-12 (schematic CAD). Not test-built |
| E220-S1P, C300-V4, C300-MIX24, C300-12V | see the plan | not started |

## Manual builder (any STEP file)

`step_to_manual.py` turns any STEP assembly into a Markdown build manual, one step per sub-assembly, bottom-up. It reads the standard product-structure entities, so it isn't tied to the Duender. Pass `--example` with a Markdown manual to copy its heading levels, "Step N" titles and bullet character. PDF examples aren't supported yet.

```
python3 step_to_manual.py assembly.step --example my-manual.md -o manual.md
python3 test_step_to_manual.py
```

Standard library only. CI runs the same test on every push and pull request (`.github/workflows/tests.yml`, GitHub-hosted runner because this repo is public). The repo move/rename and the `examples/duender` layout are still to do.

Images are in `images/` and stored with **Git LFS**. Run `git lfs install` once on each machine (Windows D: and lambda2), then `git lfs pull`.

To build the manuals, install dependencies:
```bash
pip install -r requirements.txt
```
