# Handover Note · Dashboard USAdrop (cleaned)

How this file is organized, so anyone can find anything in 5 seconds.

1. **Four pages, in build order.** 00_Cover (this note) · 01_HiFi (every screen) · 02_Components (foundations and components) · 99_Archive (Old Design and Backup, read-only). If it is not on these pages, it is not part of the product.
2. **One section per product module, in sidebar order.** 01_HiFi has 13 numbered sections, from 01 · Navigation to 13 · Academy. Screens are named Module / Screen / State, so typing "Orders /" in the layers search lists every Orders screen.
3. **Components and layers follow one convention.** Components: Type / Variant / State with a Size property (Button / Primary / Hover, Size=Large). Icons: Icon / name / px. Inner layers are named by role and first label: Row · Order Date, Stack · Payment Status, Card Surface, Divider, Photo.

## Naming cheat sheet

| What | Pattern | Example |
|---|---|---|
| Section | NN · Module | 05 · Sourcing |
| Screen | Module / Screen / State | Sourcing / Product Sourcing / Step 1 Request Form |
| Component | Type / Variant / State + Size | Button / Ghost / Disabled, Size=Small |
| Icon | Icon / name / px | Icon / calendar-plus / 24 |
| Layer | Role · first label | Row · Order Date |

Left for a next pass: duplicated icon components inside screens (check ×4, eye ×3, times ×3) should be merged into one library; 93 icon instances come from an external library and keep its names.
