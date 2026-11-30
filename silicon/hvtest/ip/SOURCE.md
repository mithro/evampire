# wafer.space identification cells

The four GDS files in this folder are unmodified copies from the wafer.space
project template for gf180mcu.

- Source: https://github.com/wafer-space/gf180mcu-project-template
- Commit: 01a69b1d2581e11bb1fa3cdd433ccd70d85929be (2026-11-26)
- Path in the source: `ip/<cell>/gds/<cell>.gds`
- Licence: Apache License 2.0 (the `LICENSE` file of the source repository;
  its `AUTHORS.md` names Leo Moser)

| File | Size (µm) | SHA-256 |
|---|---|---|
| `gf180mcu_ws_ip__qrcode_id.gds` | 142.8 × 142.8 | `41080172af7f444881dba5d7c9521042ef0e996400f21dd7f68aa428d17ff684` |
| `gf180mcu_ws_ip__shuttle_id.gds` | 195.5 × 59.5 | `6c112fbba8bf3b65f4a22fd5a51ef5bd077a029aca165c60cb4d0bcf13dec51a` |
| `gf180mcu_ws_ip__project_id.gds` | 195.5 × 59.5 | `31e1e27e0e4ba5f881933f3fd73eb2e3a97c8f1b8ac4e5a2f0eb97207eec1f31` |
| `gf180mcu_ws_ip__marker.gds` | 245 × 245 | `5621522f25558d6850c7355a28caa7c7d7fc923640352a20165646a565f0638f` |

Each cell holds placeholder shapes on Metal1 to Metal5 and a boundary box on
layer 0/0 (PR_bndry). The two text cells also hold a box on 152/5 (PMNDMY, no
dummy Poly2 or metal fill) and on 111/5 (NDMY, no dummy COMP fill); the QR code
cell holds the PMNDMY box only, and the marker neither.

`idcells.py` places the first three in the layout. The marker is kept here for
`check_id.py`, which compares bounding boxes with these files; the layout does
not hold it (see `idcells.py`).
