# Three normal-support workloads

Run `python3 models.py settings.json` in the extracted directory with Python 3.9 or later. No external packages are required. This writes array.3mf, canopy.3mf, rack.3mf and one layout JSON per model. Use the generated build transforms without auto-arranging. The array must have 16 objects at 54 mm pitch with 10 mm gaps. The first and last centers are (29,29) and (191,191) mm.

Load as a project. Check the effective printer and filament and explicitly override layer height and support style. The included starting settings use 0.20 mm and default style. For this test use Creality K1C, 220×220 mm, 0.4 mm nozzle, Generic PLA @K1C-all, 0.24 mm layer height, 0.20 mm first layer, two walls, 15% infill, supports enabled, normal(auto), grid, rectilinear base at 2.5 mm spacing, 0.2 mm top/bottom gap and 0.35 mm XY clearance. Confirm G-code config and compare executable commands. These synthetic fixtures are for slicing, with no physical print validation.

Run `shasum -a 256 -c models.sha` to check exact file reproduction. The JSON files include mesh hashes for comparing geometry separately. The generator alone also works without settings.json for geometry-only testing.
