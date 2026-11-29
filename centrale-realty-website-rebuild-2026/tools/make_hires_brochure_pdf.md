# High-resolution brochure PDFs (8424 Annsbury)
The normal PDFs are vector text (sharp at any zoom). For a flattened 1200 dpi copy:
1. Copy brochures/8424-annsbury-brochure.html and its fonts/ to a temp folder, upscale the photos 3x with Lanczos plus a mild unsharp mask, print to PDF with headless Chrome.
2. pdftoppm -r 1200 -jpeg -jpegopt quality=88 vec.pdf pg   (10200 x 13200 px per page)
3. img2pdf the page JPEGs at 8.5 x 11 in, then copy the Realtor.com link annotation back with pikepdf.
Use -r 600 for a copy small enough to text (about 4 MB).
