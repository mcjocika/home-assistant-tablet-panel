# 3D-printed GT-P5220 wall enclosure

[🇭🇺 Magyar](README.hu.md) · [Home](../README.en.md)

## 1. Design concept

The goal is a compact two-part wall enclosure with accessible controls, camera and cable openings.

![Earlier V2 CAD preview](../docs/images/frame-v2-preview.png)

*Earlier V2 rendering, not the V2.5 geometry.*

## 2. Design files and dimensions

- [V2.5 Fusion 360 package](Galaxy_Tab3_GT_P5220_V25_Fusion360.zip): editable design, source + manifest.
- [V2.5 source](fusion-v2.5/Galaxy_Tab3_GT_P5220_V25.py): native sketches, extrusions, lofts, cuts and fillets, not an imported mesh.
- [Legacy V2 prototype archive](legacy-v2/Galaxy_Tab3_V2_CN1509.zip): front/back STL files, STEP files, Fusion assembly references, generator and preview. **These are V2, not V2.5**. Reference models are not print parts. Earlier fit is not guaranteed.

The target tablet is GT-P5220 (243.1 × 176.1 × 8 mm). V2.5 design envelope approximately 249.6 × 232.45 × 40 mm; nominal display opening 224 × 144 mm with additional camera/control cutouts. Several control and electronics dimensions are estimated, not manufacturer-certified. The original installed prototype was usable but the lower support and USB cable access could improve. Do not assume the deployed holder was exactly V2.5.

## 3. Generate the V2.5 print geometry

1. Extract the V2.5 Fusion package to a normal folder. In Autodesk Fusion, open **Scripts and Add-Ins** (Shift+S), add the folder containing the matching .py and .manifest and run the script.
2. Review generated front and rear components. Save an editable Fusion design; export each printable component separately as STL/3MF or STEP. Reference tablet and electronics bodies are **not** printable parts.
3. Inspect the exported mesh and actual slicer fit. The intended Bambu Lab P1S build volume is nominally 256 × 256 × 256 mm. Check exclusion zones, actual clearance, brim/support and orientation. Do not disable the exclusion zone. The original compact version specifies 2 mm side walls; check stiffness on your material before committing to a full print.
4. Verify tablet, button, camera, ports, wall fasteners and USB bend allowance with a physical test piece. Choose suitable fastening, enclosure materials, ventilation and cable strain relief. Keep power equipment independently safe and accessible. The electronics reference cavity is not an approved electrical enclosure.

**V2.5 file status:** Fusion source available; STL export pending. V2 STL/STEP is a separate revision. The source has not yet been independently rerun.

See the actual installed panel and separate experimental power build in the [photo documentation](power-build.md).

## 4. The installed prototype

![The installed tablet](../docs/images/build/mounted-panel-redacted.webp)

The enclosure is in use. The exact installed revision is unverified.
