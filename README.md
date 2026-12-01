# The Cigar Company | Alliance Global Inc.: website

A static website: plain HTML, CSS and a little JavaScript. There is no build step and nothing to install.

## Preview on your computer

Open `index.html` in a browser. Or, from this folder, run `python3 -m http.server 8000` and visit http://localhost:8000. The page loads two fonts (Cormorant Garamond and Figtree) from Google Fonts, so it needs an internet connection to look its best.

## Publish on GitHub Pages

1. Create a repository, for example `thecigarcompany`, and push the contents of this folder to the `main` branch. `index.html` must sit at the top level of the repository.
2. In the repository, open Settings, then Pages. Under Source choose "Deploy from a branch", pick the `main` branch and the `/ (root)` folder, and save.
3. After a minute or two the site is live at `https://USERNAME.github.io/REPOSITORY/`.

The file `404.html` uses paths that start at the site root, so it displays correctly on a custom domain or on a `USERNAME.github.io` user site. On a plain project address it will appear without styling; that is harmless.

## Connect a domain later

1. Add a file named `CNAME` at the top level of the repository. It contains only the domain on one line, for example `www.yourdomain.com`.
2. At the domain registrar, create these DNS records:
   * for the bare domain (apex), four A records: 185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153
   * for `www`, one CNAME record pointing to `USERNAME.github.io`
3. In Settings, Pages, enter the custom domain and switch on "Enforce HTTPS" once GitHub offers it (this can take up to an hour).

## Everyday edits

* **Contact email and enquiry form:** `assets/js/config.js`. While `email` is empty the form is hidden and only the address and phone number show. Once you add an address, the form appears and opens the visitor's email program.
* **Company and brand cards and their detail windows:** every card on the home page opens a window with more details. The text, formats and tables for all of them live in `tools/content.py`. After editing it, run `python3 tools/build.py` from the repository root (plain Python 3, nothing to install); it rewrites `index.html` and `404.html`. You can also edit `index.html` directly, but then a later run of the script will overwrite your changes, so pick one way of working.
* **New and upcoming brands** (Les Fines Lames, Cedar & Calf, Artista, Barreda): the section with `id="launches"` in `index.html`, and their windows in `tools/content.py` (the `LAUNCH` list). When a brand launches, add it to `BRANDS` in `tools/content.py` and remove its card from the launches section.
* **Numbers in the dark strip** (importing since, associated companies, brands, launches): the section with class `stats`.
* **Associated companies:** the `PARTNERS` list in `tools/content.py`.
* **Colours:** the variables at the top of `assets/css/style.css`.
* **Images:** `assets/img`. The logo emblem (`logo-icon.png`, `logo-icon-small.png`) was cut from the logo file supplied. Replace it with a high resolution version when available, keeping the same file names.

## Logos and pictures on the cards

Each card has a small badge. Where artwork was available it shows it; otherwise it shows a monogram placeholder.

* **Taken from the company's own catalogue PDFs:** King Edward, BlackStone, Vasco da Gama, Montosa, Buena Vista Incognito (Tabaco Incognito emblem), Carlos André Airborne, Oliva (and Nub in its window) and the Arnold André logo. These are crops and pack shots, so the quality is limited by the PDF.
* **Placeholders (no artwork available yet):** Swisher, J. Cortès Cigars, Imperial Brands, Swisher Sweets, Handelsgold and RIZLA. This site could not download logos from the web, and the catalogues do not contain them.
* **To replace a placeholder,** save the logo as a PNG (transparent background preferred, roughly square or wide, at least 300 pixels) in `assets/img/brands/` using these exact names: `swisher.png`, `j-cortes.png`, `imperial-brands.png`, `swisher-sweets.png`, `handelsgold.png`, `rizla.png`. It appears automatically on the card; no other change is needed. The tile behind it is white, so use a version of the logo that works on white. For a different tile colour or for a larger picture inside the window, add the file name to `ART` and `GALLERY` in `tools/content.py` and run `python3 tools/build.py`.
* Use the official brand assets, which manufacturers normally provide to their distributors, and check that reuse on the website is allowed.

## Detail windows

Selecting a card opens a window; Esc, the close button or a click outside closes it. A window can be linked directly by adding `#b-` and the card name to the address, for example `index.html#b-oliva` or `index.html#b-king-edward`. The "Enquire" button scrolls to the contact section and, once an email address is set in `config.js`, prefills the message.

The wording in the windows comes from the catalogues and from public company information (founding years, owners, locations). Please have it read through by the company before launch.

## Points to confirm with the company

* **Spelling of the fourth new brand.** The email says "Baredda"; the site says "Barreda", which is the Nicaraguan cigar brand a web search finds. Search `index.html` and `tools/content.py` for `Barreda` to change it.
* **Founding year.** The email says the company has been importing since 2015; the earlier catalogue says it was founded in 2014. The site uses 2015.
* **Logo file.** The supplied PDF is a screenshot of the BrandCrowd editor at low resolution. A purchased, full size download (ideally SVG or large PNG) will look sharper, and BrandCrowd's licence terms should be checked, including whether the design is exclusive.
* **Associated companies.** The email lists four: Swisher, Arnold André, J. Cortès and Imperial Brands. Scandinavian Tobacco Group (Balmoral, Don Tomás, Macanudo, CAO, Silencio) and Tuttle (Barkleys) are no longer shown. The shorter catalogue still has Don Tomás pages, so confirm whether it stays.
* **Brands from the shorter catalogue** that the email does not mention: Buena Vista Incognito and Carlos André Airborne (both Arnold André) and the Nub range (shown under Oliva). Confirm these are in the portfolio.
* **Cedar & Calf, Artista and Barreda:** more descriptive text once available.
* **Spelling of Handelsgold.** The email and catalogue write "Handlesgold"; Arnold André's registered trademark is "Handelsgold", which the site uses.
* **Nub Maduro wrapper.** The catalogue text calls it a Brazilian wrapper, its specification line says Mexico. The site shows only "Maduro".
* **Carlos André Airborne Toro.** The catalogue gives no dimensions for it, so the window asks visitors to enquire.
* **Imperial Brands and Belgium.** The email says "Imperial Brands, Belgium". Imperial's group headquarters are in Bristol, United Kingdom, and RIZLA papers are made at a factory in Belgium; the window says both.
* **Brands without catalogue pages** (Swisher Sweets, Handelsgold, RIZLA): their windows are short and ask visitors to enquire. Product sheets from the manufacturers would let us add formats.
* **Enquiry email address** for `config.js`.
* **"India's leading"** is the company's own wording from the email. Keep it only if it can be supported.
* **Tobacco advertising rules** in India and in any other country the site is aimed at. The site is written as trade and company information with an age confirmation screen; it shows no prices and sells nothing. Local legal advice is worth having before launch.
