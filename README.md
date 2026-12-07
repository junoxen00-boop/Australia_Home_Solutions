# Australia Home Solution V2
Fresh standalone V1 design upgraded for SEO, answer engines and generative search. Original screenshot-derived assets and three typefaces retained.

## Preview
Open index.html or run `python -m http.server 8000` in this folder, then visit http://localhost:8000.

## Release
Run `python prepare_release.py --domain https://YOUR-VERIFIED-DOMAIN.com.au --output release` (replace domain). Upload ONLY the contents of release/ to the web root. The script generates absolute canonical URLs, Open Graph images, organisation identifiers, XML sitemap and robots.txt. Do not deploy with an example domain. Configure HTTPS and a single canonical hostname; redirect /index.html to / on the host where supported.

## Business approval before launch
Confirm legal name, ABN, NDIS registration, building credentials, service areas, phone/email, actual property details, consent to use photos and organisation privacy policy. None are invented. Current enquiry creates a local text file only; connect a secure approved backend before collecting enquiries. Privacy and accessibility pages describe the current implementation, not certified compliance. No verified vacancies are advertised. Replace screenshot crops with originals when available.

## Search setup
Submit sitemap.xml in Google Search Console and Bing Webmaster Tools; check indexing, canonical resolution, structured data and mobile performance. Ensure CDN/firewall allows intended search crawlers. Review Google Search Central AI guidance: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide . No special AI markup or llms.txt is necessary for Google. Monitor actual search positions, impressions, clicks and AI citations after indexing. No ranking is guaranteed.

## Content sources
Official NDIS provider guide, SDA design standards and property finder are linked in the website. Review content before publishing and periodically afterwards. No artificial reviews, credentials, location pages or ranking promises.
