# Build manuals

> **ARCHIVED**
> This repository is archived. The active development and manual generation
> have moved to the Toolchanger-Research repository. See `NOTICE.md` for
> licensing details.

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

Images are in `images/` and stored with **Git LFS**. Run `git lfs install` once on each machine (Windows D: and lambda2), then `git lfs pull`.
