# Australia Home Solutions – Version 2

## Website Overview

Australia Home Solutions is a redesigned version of the original website, built with a fresh, standalone design. The updated website focuses on improving the overall user experience, search engine visibility and compatibility with AI-powered search platforms.

The original visual assets, including images taken from the supplied screenshots, have been retained. The design also continues to use the three selected font families to maintain visual consistency.

## Previewing the Website

To preview the website locally, open the `index.html` file in your browser.

Alternatively, you can start a local development server by running:

```bash
python -m http.server 8000
```

Then open the following address in your browser:

`http://localhost:8000`

## Preparing the Website for Launch

Before deploying the website, generate the production-ready files using the following command:

```bash
python prepare_release.py --domain https://YOUR-VERIFIED-DOMAIN.com.au --output release
```

Replace the example domain with the actual domain that has been confirmed for the business.

The script automatically prepares the production files, including:

- Canonical URLs for each page.
- Open Graph image references for social media sharing.
- Organisation identifiers.
- XML sitemap.
- Robots.txt file.

Once the files have been generated, upload only the contents of the `release/` folder to your hosting provider's web root.

Make sure HTTPS is enabled and that the website uses one consistent primary domain. Where supported by your hosting configuration, redirect `/index.html` to the homepage (`/`).

Do not publish the website using an example or unverified domain.

## Details to Confirm Before Launch

A few business details need to be confirmed before the website goes live:

- Official business name and ABN.
- NDIS registration status.
- Relevant building licences and professional credentials.
- Actual service locations and coverage areas.
- Business contact number and email address.
- Accurate property information and availability.
- Permission to use all photographs and visual assets.
- The organisation's approved privacy policy.

These details have deliberately not been assumed or invented.

The current enquiry form only saves information locally as a text file. It is not yet connected to a secure backend. Before accepting real customer enquiries, an approved and secure submission system must be implemented.

The privacy and accessibility pages describe the website's current features and implementation. They should not be treated as evidence of certified compliance.

No property vacancies are currently advertised as verified or available.

Where possible, replace the cropped images taken from the original screenshots with the original, full-quality image files.

## SEO, AEO and GEO Setup

The website has been structured with search engine optimisation, answer engine optimisation and generative engine optimisation in mind.

After deployment, complete the following steps:

1. Add the website to Google Search Console.
2. Submit the generated XML sitemap.
3. Register the website with Bing Webmaster Tools.
4. Check that all important pages can be indexed by search engines.
5. Verify canonical URLs and structured data.
6. Test the website's mobile usability and loading performance.
7. Ensure that the CDN and firewall settings allow legitimate search engine crawlers to access the website.

For additional guidance, refer to Google's official documentation:

https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

There is no requirement to add special AI markup or an `llms.txt` file to appear in Google's AI search experiences.

Once the website is live and indexed, regularly monitor its performance, including:

- Organic search impressions and clicks.
- Keyword rankings and search visibility.
- Website traffic from organic search.
- Search engine indexing status.
- Visibility and citations across AI-powered search platforms.

SEO and AI search visibility take time to develop. No particular ranking, traffic level or search result placement can be guaranteed.

## Content and Research References

The service information and website content are supported by links to relevant official NDIS resources on the individual service pages.

All content should be reviewed and approved before publication to ensure that it accurately represents the organisation's services and current requirements.

Business information, service descriptions and supporting references should also be reviewed periodically and updated whenever necessary.

The website does not include fabricated customer reviews, unverified professional credentials, unsupported service locations or promises of search engine rankings.