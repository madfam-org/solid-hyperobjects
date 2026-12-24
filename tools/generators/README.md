# Cartridge generators and checks

Scripts used to build and verify the parts added in November 2026 (index carriage, indexed column, pulley
block and the related mating frames). They were kept outside the repository until 2026-12-16.

| Script | Usage | What it does |
|---|---|---|
| `gen_index_carriage.py`, `gen_indexed_column.py`, `gen_pulley_block.py` | `python3 <script> <out/project.json>` | Writes the cartridge manifest (`project.json`) for that part |
| `verify_cartridge.py` | `python3 verify_cartridge.py <cartridge-dir>` | Renders the cartridge at defaults, every preset and parameter corners, and reports validity |
| `draw.py` | `python3 draw.py <cartridge-dir> <part> <out> ['{"param": value}']` | Renders one part to a file |
| `probe_pb.py` | `python3 probe_pb.py <source.py> <out>` | Probes a pulley-block source in isolation |

`verify_cartridge.py`, `draw.py` and `probe_pb.py` need CadQuery.
