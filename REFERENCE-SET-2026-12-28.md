# Suzani reference set — 2026-12-28

Documentable reference images from reputable open-access museums, harvested Dec 28, 2026 because Ed will not travel to Central Asia soon (supplier working out). This set carries the Tier 1/3 basis role in place of in-person labelled display (see SOURCES-DRAFT-2026-12-28.md). **Museum label is caption fact, not proof**: labels copied verbatim, attribution language preserved ("probably", "or", "present-day"). Call from construction before label; uncertain stays uncertain, no lean.

## Method

- APIs: Met collectionapi (v1.1 search — v1 search retired Oct 1, 2026; objects endpoint v1), Cleveland openaccess-api, Art Institute of Chicago api.artic.edu (IIIF images). Search terms: suzani, embroidery Uzbekistan/Tajik/Turkmen/Kazakh, Lakai, palak, Bukhara, Samarkand, Shakhrisabz/Shahrisabz, Nurata, Fergana, Khujand, Uzbek, Central Asia, chyrpy, tuskiiz, plus Met-only Tashkent/Samarkand/Kazakh/Tekke/Yomut/Fergana/Khiva/Karakalpak checks.
- Kept only: image present, CC0/public domain explicit in API (Met isPublicDomain, Cleveland share_license_status CC0, AIC is_public_domain), title/date/culture-or-place present, textile/embroidery relevant. Excluded ikat-only, carpets, metalwork, non-Central-Asian false hits.
- 513 candidate records screened -> 52 keyword-relevant -> **39 kept** (cap ~60 not reached; quality over count). Images in `reference-images/`, named `<museum>-<accession>.jpg`, all verified JPEG, ~52 MB total. Whole-cloth front views predominate; no reverse views in primary images (Met additionalImages exist for some records — counts in harvest notes, not downloaded).
- Known image quirk: Met 60.115a/b/c share one identical primary image file (same bytes) — three fragment records, one photograph. AIC 1919.654 IIIF served only at 400px width (843/max returned 403).
- AIC accession = main_reference_number (reference_number field null in API). AIC description field is CC BY per API license_text; paraphrased below, not copied wholesale.

## Coverage

By museum: Met 20, Cleveland 12, AIC 7 = 39.

| Label type (as museum labels it) | Pieces |
|---|---|
| Bukhara | 24 |
| Shakhrisabz | 3 |
| Nurata | 1 |
| Tajik/Ura Tube | 2 |
| Turkmen | 2 |
| Khorezm/Karakalpak | 1 |
| Uzbekistan (no town) | 6 |
| Central Asia (vague) | 1 |

Note: CMA 1940.602 counted in both Bukhara and Shakhrisabz (label: "Bukhara or Shahr-i Sabz").

### Gaps — no labelled CC0 example in these three APIs

- **Tashkent palak / oy-palak: none.** Met "Tashkent" search returned Qur'an folio, dotar, coffee pots — no embroidery. Ed's panel 1 and 4 palak calls have no CC0 museum comparator here.
- **Samarkand: none labelled.** Met "Samarkand" 78 hits, none a labelled suzani in screened set. Panel 2/3 Samarkand-type calls unanchored by this set.
- **Fergana/Kokand: none labelled** (AIC 2019.794 description mentions Bukhara and Kokand; place field only "Uzbekistan" — see flag).
- **Lakai: none** (Met search 0). **Kazakh biz/bedel keste / tuskiiz: none** (Met Kazakh hits were Caucasus Kazak carpets and non-PD metalwork). **Khujand/Istaravshan by name: none** — Tajik coverage is Ura Tube (Istaravshan's old name, per SOURCES draft) + generic Tajik veil.
- **Nurata: only 1** (Met 07.72). Shakhrisabz 3, Turkmen 2 (both garments, no panel), Tajik 2.
- **Bukhara dominates (24)** — label default risk: **[Inference]** Bukhara may be over-attributed in older museum records; do not read frequency as production share.
- All pieces 16th–19th c. except none modern: **no 20th/21st-c. machine or modern decorative comparator** in CC0 set except AIC 2001.174 chapan (machine embroidered, 19th c. label). Hand-vs-machine for Ed's five still needs reverse/stitch evidence, not this set.

## Pieces (label verbatim)

### cma-1916.1277.jpg — Embroidered Cover
- Museum: Cleveland Museum of Art | Accession: 1916.1277 | Date: 19th century
- Culture/place as labelled: "Uzbekistan, Bukhara, 19th century"
- Medium: embroidery: silk on cotton tabby ground
- Dimensions: Average: 257.9 x 157.5 cm (101 9/16 x 62 in.)
- Credit: Gift of Mr. and Mrs. J. H. Wade
- License: CC0
- Object: https://clevelandart.org/art/1916.1277 | Image: https://openaccess-cdn.clevelandart.org/1916.1277/1916.1277_web.jpg

### cma-1918.19.jpg — Panel, Probably from a Curtain
- Museum: Cleveland Museum of Art | Accession: 1918.19 | Date: 19th century
- Culture/place as labelled: "Uzbekistan, Bukhara, 19th century"
- Medium: embroidery: silk on cotton tabby ground
- Dimensions: Average: 181.6 x 50.2 cm (71 1/2 x 19 3/4 in.)
- Credit: Gift of J. H. Wade
- License: CC0
- Object: https://clevelandart.org/art/1918.19 | Image: https://openaccess-cdn.clevelandart.org/1918.19/1918.19_web.jpg

### cma-1918.20.jpg — Part of a Curtain (Two Widths)
- Museum: Cleveland Museum of Art | Accession: 1918.20 | Date: 19th century
- Culture/place as labelled: "Uzbekistan, Bukhara, 19th century"
- Medium: silk embroidery on cotton
- Dimensions: Average: 231.1 x 73.7 cm (91 x 29 in.)
- Credit: Gift of J. H. Wade
- License: CC0
- Object: https://clevelandart.org/art/1918.20 | Image: https://openaccess-cdn.clevelandart.org/1918.20/1918.20_web.jpg

### cma-1918.22.jpg — Suzani: Curtain or Bed Cover
- Museum: Cleveland Museum of Art | Accession: 1918.22 | Date: c. 1800
- Culture/place as labelled: "Uzbekistan, Bukhara"
- Medium: Cotton: plain weave; silk: embroidery
- Dimensions: Average: 237.5 x 163.2 cm (93 1/2 x 64 1/4 in.)
- Credit: Gift of J. H. Wade
- License: CC0
- Object: https://clevelandart.org/art/1918.22 | Image: https://openaccess-cdn.clevelandart.org/1918.22/1918.22_web.jpg

### cma-1918.27.jpg — Panel, Probably from a Curtain
- Museum: Cleveland Museum of Art | Accession: 1918.27 | Date: 1800s
- Culture/place as labelled: "Uzbekistan, Bukhara"
- Medium: embroidery: silk on cotton tabby ground
- Dimensions: Average: 51.1 x 176.5 cm (20 1/8 x 69 1/2 in.)
- Credit: Gift of J. H. Wade
- License: CC0
- Object: https://clevelandart.org/art/1918.27 | Image: https://openaccess-cdn.clevelandart.org/1918.27/1918.27_web.jpg

### cma-1940.598.jpg — Suzani: Divan Cover
- Museum: Cleveland Museum of Art | Accession: 1940.598 | Date: 1700s
- Culture/place as labelled: "Uzbekistan, Bukhara"
- Medium: Cotton: plain weave; silk: embroidery
- Dimensions: Average: 166.4 x 101.6 cm (65 1/2 x 40 in.)
- Credit: Bequest of James Parmelee
- License: CC0
- Object: https://clevelandart.org/art/1940.598 | Image: https://openaccess-cdn.clevelandart.org/1940.598/1940.598_web.jpg

### cma-1940.602.jpg — Wall Hanging
- Museum: Cleveland Museum of Art | Accession: 1940.602 | Date: 1850–1899
- Culture/place as labelled: "Uzbekistan, Bukhara or Shahr-i Sabz, 19th century"
- Medium: Silk, cotton; plain weave, embroidery, tambour chain stitch
- Dimensions: Average: 248.5 x 161.3 cm (97 13/16 x 63 1/2 in.)
- Credit: Bequest of James Parmelee
- License: CC0
- Object: https://clevelandart.org/art/1940.602 | Image: https://openaccess-cdn.clevelandart.org/1940.602/1940.602_web.jpg

### met-08.108.2.jpg — Cover
- Museum: Metropolitan Museum of Art | Accession: 08.108.2 | Date: 19th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Silk on linen
- Dimensions: H. 116 in.(294.6 cm) W. 92 in. (233.7 cm)
- Credit: Rogers Fund, 1908
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/445244 | Image: https://images.metmuseum.org/CRDImages/is/original/4028.jpg

### met-08.16.1.jpg — Hanging
- Museum: Metropolitan Museum of Art | Accession: 08.16.1 | Date: probably 18th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Silk, cotton; embroidered
- Dimensions: H. 93 in. (236.2 cm) W. 72 in. (182.9 cm)
- Credit: Rogers Fund, 1908
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/445226 | Image: https://images.metmuseum.org/CRDImages/is/original/3864.jpg

### met-17.123.4.jpg — Hanging
- Museum: Metropolitan Museum of Art | Accession: 17.123.4 | Date: 18th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Cotton, silk; embroidered
- Dimensions: H. 50 in. (127 cm) W. 36 in. (91.4 cm)
- Credit: Rogers Fund, 1917
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/446968 | Image: https://images.metmuseum.org/CRDImages/is/original/36934.jpg

### met-17.123.5.jpg — Textile Fragment
- Museum: Metropolitan Museum of Art | Accession: 17.123.5 | Date: 18th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Cotton, silk; embroidered
- Dimensions: H. 50 in. (127 cm) W. 36 in. (91.4 cm)
- Credit: Rogers Fund, 1917
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/446969 | Image: https://images.metmuseum.org/CRDImages/is/original/36929.jpg

### met-17.123.6.jpg — Textile Fragment
- Museum: Metropolitan Museum of Art | Accession: 17.123.6 | Date: 16th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Cotton, silk; embroidered
- Dimensions: H. 51 in. (129.5 cm) W. 38 in. (96.5 cm)
- Credit: Rogers Fund, 1917
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/446970 | Image: https://images.metmuseum.org/CRDImages/is/original/36933.jpg

### met-21.114.3.jpg — Cover
- Museum: Metropolitan Museum of Art | Accession: 21.114.3 | Date: early 19th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Silk on linen; embroidered
- Dimensions: H. 63 3/4 in. (161.9 cm) W. 95 in. (241.3 cm)
- Credit: Gift of Lily S. Place, 1921
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/447384 | Image: https://images.metmuseum.org/CRDImages/is/original/DP107287.jpg

### met-21.114.4.jpg — Hanging
- Museum: Metropolitan Museum of Art | Accession: 21.114.4 | Date: early 19th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Silk on linen; embroidered
- Dimensions: H. 89 in. (226.1 cm) W. 72 in.(182.9 cm)
- Credit: Gift of Lily S. Place, 1921
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/447385 | Image: https://images.metmuseum.org/CRDImages/is/original/48354.jpg

### met-26.84.jpg — Hanging
- Museum: Metropolitan Museum of Art | Accession: 26.84 | Date: 18th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Linen; embroidered in silk
- Dimensions: L. 47 in. (119.4 cm) W. 35 1/2 in. (90.2 cm)
- Credit: Rogers Fund, 1926
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/447913 | Image: https://images.metmuseum.org/CRDImages/is/original/63440.jpg

### met-33.39.77.jpg — Textile Fragment
- Museum: Metropolitan Museum of Art | Accession: 33.39.77 | Date: 18th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Linen; embroidered in silk
- Dimensions: H. 72 in. (182.9 cm) W. 16 1/4 in. (41.3 cm)
- Credit: Gift of Mrs. Van Santvoord Merle-Smith, 1933
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/448922 | Image: https://images.metmuseum.org/CRDImages/is/original/92396.jpg

### met-49.32.102.jpg — Hanging
- Museum: Metropolitan Museum of Art | Accession: 49.32.102 | Date: 19th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Linen, silk thread; embroidered
- Dimensions: H. 87 in. (221 cm) W. 65 in. (165.1 cm)
- Credit: Anonymous Gift, 1949
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/450994 | Image: https://images.metmuseum.org/CRDImages/is/original/144496.jpg

### met-60.115a.jpg — Fragment of Cover
- Museum: Metropolitan Museum of Art | Accession: 60.115a | Date: 1891
- Culture/place as labelled: "probably Bukhara, present-day Uzbekistan"
- Medium: Velvet; embroidered in gold and silver wrapped thread
- Dimensions: H. 41 in. (104.1 cm) W. 45 in. (114.3 cm)
- Credit: Rogers Fund, 1960
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/451626 | Image: https://images.metmuseum.org/CRDImages/is/original/171405.jpg

### met-60.115b.jpg — Fragment of Cover
- Museum: Metropolitan Museum of Art | Accession: 60.115b | Date: 1891
- Culture/place as labelled: "probably Bukhara, present-day Uzbekistan"
- Medium: Velvet; embroidered in gold and silver wrapped thread
- Dimensions: H. 41 in. (104.1 cm) W. 45 in. (114.3 cm)
- Credit: Rogers Fund, 1960
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/455297 | Image: https://images.metmuseum.org/CRDImages/is/original/171405.jpg

### met-60.115c.jpg — Fragment of Cover
- Museum: Metropolitan Museum of Art | Accession: 60.115c | Date: 1891
- Culture/place as labelled: "probably Bukhara, present-day Uzbekistan"
- Medium: Velvet; embroidered in gold and silver wrapped thread
- Dimensions: H. 41 in. (104.1 cm) W. 45 in. (114.3 cm)
- Credit: Rogers Fund, 1960
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/455298 | Image: https://images.metmuseum.org/CRDImages/is/original/171405.jpg

### met-61.80.16.jpg — Hanging
- Museum: Metropolitan Museum of Art | Accession: 61.80.16 | Date: 18th–19th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Linen; embroidered in silk
- Dimensions: H. 89 1/2 in. (227.3 cm) W. 74 1/2 in. (189.2 cm)
- Credit: Gift of Alan L. Wolfe, 1961
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/451647 | Image: https://images.metmuseum.org/CRDImages/is/original/172345.jpg

### met-63.61.jpg — Hanging
- Museum: Metropolitan Museum of Art | Accession: 63.61 | Date: 18th–19th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Linen; embroidered in cotton
- Dimensions: H. 90 in. (228.6 cm) W. 78 in. (198.1 cm)
- Credit: Gift of G. Gustav Steiner, 1963
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/451703 | Image: https://images.metmuseum.org/CRDImages/is/original/184386.jpg

### met-C.I.51.100.jpg — Kaftan
- Museum: Metropolitan Museum of Art | Accession: C.I.51.100 | Date: 19th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Silk, metal wrapped thread; embroidered
- Dimensions: Length at CB: 60 in. (152.4 cm)
- Credit: Purchase, Irene Lewisohn Bequest, 1951
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/85552 | Image: https://images.metmuseum.org/CRDImages/is/original/CI51.100_F.jpg

### met-C.I.52.45.jpg — Kaftan
- Museum: Metropolitan Museum of Art | Accession: C.I.52.45 | Date: late 18th–early 19th century
- Culture/place as labelled: "Bukhara, present-day Uzbekistan"
- Medium: Silk, metal wrapped thread; embroidered
- Dimensions: Length at CB: 5305 in. (13474.7 cm)
- Credit: Gift of Mrs. Robert L. Dodge, 1852
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/85553 | Image: https://images.metmuseum.org/CRDImages/is/original/CI52.45_F.jpg

### cma-1916.1412.jpg — Man's surcoat (khalat)
- Museum: Cleveland Museum of Art | Accession: 1916.1412 | Date: late 1800s
- Culture/place as labelled: "Uzbekistan, Shahr-i Sabz"
- Medium: Silk: embroidery, cross-stitch
- Dimensions: Overall: 150 x 218.4 cm (59 1/16 x 86 in.)
- Credit: Gift of Mr. and Mrs. J. H. Wade
- License: CC0
- Object: https://clevelandart.org/art/1916.1412 | Image: https://openaccess-cdn.clevelandart.org/1916.1412/1916.1412_web.jpg

### cma-2016.89.jpg — Suzani with floral sprays
- Museum: Cleveland Museum of Art | Accession: 2016.89 | Date: 1800–1850
- Culture/place as labelled: "Central Asia, South West Uzbekistan, Shakhrisyabz"
- Medium: Cotton: plain weave, 6 strips; silk: embroidery; filling stitch: kanda xajol, occasionally bosma; outlining stitch: ilmoq
- Dimensions: Overall: 227.3 x 177.8 cm (89 1/2 x 70 in.)
- Credit: Gift of John and Fausta Eskenazi in honor of Louise W. Mackie and in celebration of the museum’s centennial
- License: CC0
- Object: https://clevelandart.org/art/2016.89 | Image: https://openaccess-cdn.clevelandart.org/2016.89/2016.89_web.jpg

### met-07.72.jpg — Hanging
- Museum: Metropolitan Museum of Art | Accession: 07.72 | Date: early 19th century
- Culture/place as labelled: "Nurata, present-day Uzbekistan"
- Medium: Silk embroidery on cotton; couching, chain, satin, and buttonhole stitches
- Dimensions: H. 85 1/2 in. (217.2 cm) W. 67 in. (170.2 cm)
- Credit: Rogers Fund, 1907
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/444991 | Image: https://images.metmuseum.org/CRDImages/is/original/DP107274.jpg

### cma-1916.1235.jpg — Wedding Veil
- Museum: Cleveland Museum of Art | Accession: 1916.1235 | Date: 1800s
- Culture/place as labelled: "Tajikistan, Tajik tribe, 19th century"
- Medium: silk, cotton, embroidery
- Dimensions: Average: 76.2 x 75.6 cm (30 x 29 3/4 in.)
- Credit: Gift of Mr. and Mrs. J. H. Wade
- License: CC0
- Object: https://clevelandart.org/art/1916.1235 | Image: https://openaccess-cdn.clevelandart.org/1916.1235/1916.1235_web.jpg

### cma-1916.1311.jpg — Curtain or bedcover
- Museum: Cleveland Museum of Art | Accession: 1916.1311 | Date: early 1800s
- Culture/place as labelled: "Tajikistan, Ura Tube"
- Medium: plain weave: cotton; embroidery: silk
- Dimensions: Average: 216.5 x 188.6 cm (85 1/4 x 74 1/4 in.)
- Credit: Gift of Mr. and Mrs. J. H. Wade
- License: CC0
- Object: https://clevelandart.org/art/1916.1311 | Image: https://openaccess-cdn.clevelandart.org/1916.1311/1916.1311_web.jpg

### met-1998.244.jpg — Coat (Choga)
- Museum: Metropolitan Museum of Art | Accession: 1998.244 | Date: mid-19th century or earlier
- Culture/place as labelled: "Present-day Turkmenistan"
- Medium: Ground fabric: hand-spun red plain-weave wool (warp and weft); embroidery: silk; facing: ikat silk (warp), cotton (weft); lining: roller-printed Russian cotton
- Dimensions: H. from shoulder to bottom hem: 50 3/4 in. (129 cm) W. of arms: 72 1/2 in. (184 cm) W. of body: 34 1/2 in. (87.6 cm)
- Credit: Purchase, Hajji Baba Club and The Page and Otto Marx Jr. Foundation Gifts, in memory of Newton Foster, 1998
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/453562 | Image: https://images.metmuseum.org/CRDImages/is/original/DP214869.jpg

### met-1999.141.jpg — Robe (Chyrpy)
- Museum: Metropolitan Museum of Art | Accession: 1999.141 | Date: first half 19th century or earlier
- Culture/place as labelled: "Turkmenistan"
- Medium: Silk; embroidered in silk thread; cotton lining
- Dimensions: L. 47 3/4 in. (121.3 cm) W. 89 1/2 in. (227.3 cm)
- Credit: Purchase, Hajii Baba Club and The Page and Otto Marx Jr. Foundation Gifts, in memory of Newton Foster, 1999
- License: CC0 (Met Open Access, isPublicDomain=true)
- Object: https://www.metmuseum.org/art/collection/search/453840 | Image: https://images.metmuseum.org/CRDImages/is/original/DP107275.jpg

### cma-2016.50.jpg — Woman's robe with crimson flora
- Museum: Cleveland Museum of Art | Accession: 2016.50 | Date: late 1800s
- Culture/place as labelled: "Uzbekistan, Karakapak Republic, Khorezm"
- Medium: Plain weave: cotton (hand-spun, indigo dyed), embroidery: silk, cotton; tablet-woven (edges)
- Dimensions: neck edge to hem: 119.4 cm (47 in.); width across shoulders: 158.1 cm (62 1/4 in.)
- Credit: Gift of Arlene C. Cooper
- License: CC0
- Object: https://clevelandart.org/art/2016.50 | Image: https://openaccess-cdn.clevelandart.org/2016.50/2016.50_web.jpg

### aic-1919.654.jpg — Suzani (large embroidered hanging or cover) **[vague label]**
- Museum: Art Institute of Chicago | Accession: 1919.654 | Date: 1825/75
- Culture/place as labelled: "Uzbekistan"
- Medium: Linen with design of leaf squares enclosing flower sprays.
- Dimensions: 232.7 × 51 cm (91 5/8 × 20 in.)
- Credit: Gift of Emma B. Hodge
- License: CC0 (AIC is_public_domain=true)
- Object: https://www.artic.edu/artworks/76338 | Image: https://www.artic.edu/iiif/2/f958d5f9-627e-4892-fba6-1ca3fe4e5f31/full/400,/0/default.jpg

### aic-1925.397.jpg — Mihrab or Jai-namaz Suzani **[vague label]**
- Museum: Art Institute of Chicago | Accession: 1925.397 | Date: 18th century
- Culture/place as labelled: "Uzbekistan"
- Medium: Linen, plain weave; pieced; embroidered with silk
- Dimensions: 138.8 × 87.8 cm (54 5/8 × 34 1/2 in.)
- Credit: Gift of Robert Allerton
- License: CC0 (AIC is_public_domain=true)
- Object: https://www.artic.edu/artworks/15768 | Image: https://www.artic.edu/iiif/2/28128004-fd8b-a78b-7ff8-0d48b696f09e/full/843,/0/default.jpg
- Description note (AIC, paraphrase): Suzanis, from the Persian (Farsi) term suzan , meaning needle, are large, hand-embroidered textiles traditionally made by women in Uzbekistan and Tajikistan as part of a bride’s dowry. Larger examples [see 2019.794] would have been used as a wall hanging or bed cover. Bukhāra, Uzbekistan, is well-known for the suzani style with its embroidered frame, as displayed on this example. This arch-like de

### aic-1925.558.jpg — Suzani (large embroidered hanging or cover) **[vague label]**
- Museum: Art Institute of Chicago | Accession: 1925.558 | Date: 19th century
- Culture/place as labelled: "Uzbekistan"
- Medium: Cotton, plain weave; embroidered with silk
- Dimensions: 231.4 × 150.2 cm (91 1/8 × 59 1/8 in.)
- Credit: Gift of Robert Allerton
- License: CC0 (AIC is_public_domain=true)
- Object: https://www.artic.edu/artworks/16236 | Image: https://www.artic.edu/iiif/2/7d2445a1-57a5-4f8b-6f22-92eed139f4eb/full/843,/0/default.jpg
- Description note (AIC, paraphrase): The term suzani comes from the Persian word for needle, but in Central Asia it specifically refers to large, spectacularly colorful textiles embroidered in silk. Suzanis were tradi­tionally used as wall hangings or as covers to wrap bedding and clothing. Produced by women, they were an essential part of a wedding dowry. Because of their size, suzanis consist of several widths of narrower cloth. Th

### aic-1937.112.jpg — Pattern **[vague label]**
- Museum: Art Institute of Chicago | Accession: 1937.112 | Date: 18th century
- Culture/place as labelled: "Uzbekistan"
- Medium: embroidery
- Dimensions: 
- Credit: Gift of Burton Y. Berry
- License: CC0 (AIC is_public_domain=true)
- Object: https://www.artic.edu/artworks/23462 | Image: https://www.artic.edu/iiif/2/29e264d1-ccfe-68ad-5cfb-06f81b58d8fa/full/843,/0/default.jpg

### aic-1937.113.jpg — Pattern **[vague label]**
- Museum: Art Institute of Chicago | Accession: 1937.113 | Date: 18th century
- Culture/place as labelled: "Uzbekistan"
- Medium: embroidery
- Dimensions: 
- Credit: Gift of Burton Y. Berry
- License: CC0 (AIC is_public_domain=true)
- Object: https://www.artic.edu/artworks/23465 | Image: https://www.artic.edu/iiif/2/ec628c51-ab35-3e77-00e4-9bbe05569780/full/843,/0/default.jpg

### aic-2019.794.jpg — Suzani (large hanging or cover) **[vague label]**
- Museum: Art Institute of Chicago | Accession: 2019.794 | Date: 1840/1890
- Culture/place as labelled: "Uzbekistan"
- Medium: Cotton, plain weave; embroidered with silk; pieced
- Dimensions: 221 × 168.9 cm (87 × 66 1/2 in.)
- Credit: Gift of Susan R. Lewis
- License: CC0 (AIC is_public_domain=true)
- Object: https://www.artic.edu/artworks/248380 | Image: https://www.artic.edu/iiif/2/a2c0e179-5afc-f007-8846-f52c40c68431/full/843,/0/default.jpg
- Description note (AIC, paraphrase): Densely embroidered with colorful silk threads, this lush hanging or cover exemplifies suzani textiles produced during the latter half of the nineteenth century in eastern Uzbekistan, particularly near the oasis cities of Bukhara and Kokand. Art historians and collectors use the term "suzani" to describe a family of embroidered textiles made in Central Asia by urban dwelling Uzbek and Tajik women.

### aic-2001.174.jpg — Chapan or Khalat (Man's Outer Robe) **[vague label]**
- Museum: Art Institute of Chicago | Accession: 2001.174 | Date: 19th century
- Culture/place as labelled: "Central Asia"
- Medium: Silk, warp-resist dyed (ikat) plain weave; center front and hem faced with cotton; machine embroidered with cotton in straight stitches; lined with cotton, plain weave; block printed; silk padding and cotton, machine stitching in cotton
- Dimensions: 160.1 × 167.8 cm (63 × 66 in.)
- Credit: Gift of Mr. and Mrs. Ralph and Mary Hays
- License: CC0 (AIC is_public_domain=true)
- Object: https://www.artic.edu/artworks/157315 | Image: https://www.artic.edu/iiif/2/a5328070-7af7-0237-cb36-e36dfbba7d9a/full/843,/0/default.jpg

## Link-only (non-CC0, NOT downloaded)

- **V&A** — rich suzani records, non-commercial terms, credit, size/project limits; commercial via V&A Images (SOURCES draft §3.3). Examples: T.51-1970 seven linen strips, pattern mismatch across joins, "Bukhara, Uzbekistan, 1850-1900" http://collections.vam.ac.uk/item/O360734 ; 1276-1874 "probably Bukhara, before 1874", bought Tehran 1874 https://collections.vam.ac.uk/item/O360731/ ; IS.1849-1883 five cotton panels, "probably Uzbekistan, c.1880", acquired Lahore 1881-2 https://collections.vam.ac.uk/item/O477195/suzani/ ; CIRC.384-1927 "probably Uzbekistan, 19th century" https://collections.vam.ac.uk/item/O360747 ; 870-1900 niche-type, "Probably Uzbekistan, 19th century" http://collections.vam.ac.uk/item/O364526 . Working-database caveat; blank place fields; old register terms are historical label, not current attribution.
- **RISD Museum** — per-object licence: 55.210 and 55.211 and 31.219A state Public Domain CC0 on object page (55.211 layout attributed Nurata region in label copy) https://risdmuseum.org/art-design/collection/hanging-or-cover-suzani-55210 https://risdmuseum.org/art-design/collection/hanging-or-cover-suzani-55211 https://risdmuseum.org/art-design/collection/suzani-31219a — **not downloaded in this pass** (task scoped downloads to Met/Cleveland/AIC; RISD CC0 is next harvest candidate, would double Nurata coverage). Counter-example: 2006.54.2 modern Nurata ca.2005 is in copyright https://risdmuseum.org/art-design/collection/suzanni-embroidery-2006542 — link only.
- **GWU Textile Museum** — no open licence verified; link only. Suzani, Uzbekistan; Tashkent, Uzbek, 19th c., 2015.11.90, Gift of Guido Goldman in honor of Bruce P. Baganz (exhibition listing) https://museum.gwu.edu/centennial-exhibition-enduring-traditions-celebrating-world-textiles-showcases-collection ; tradition page https://museum.gwu.edu/textile-traditions . Tashkent-labelled piece exists there but not CC0-downloadable — palak gap remains for open set.

## Flags

- AIC 1925.397: place field "Uzbekistan" only; description says Bukhara style/mihrab. Label type above follows place field; Bukhara is description-level, weaker.
- AIC 2019.794: place "Uzbekistan"; description "eastern Uzbekistan, particularly near the oasis cities of Bukhara and Kokand" — SOURCES draft recorded probably-Tashkent tension from web page; current API text does not say Tashkent. Preserve uncertain, no town call.
- CMA culture strings embed date/century sometimes ("Uzbekistan, Bukhara, 19th century") — copied verbatim.
- Met place strings are geography fields (city/region/country), culture field blank on kept pieces.
