# WikiAI Entity Lab — public publishing source

This dedicated repository is the GitHub Actions publisher for [Hugging Face WikiAI Entity Lab](https://huggingface.co/datasets/wikiaihu/entity-lab), **separate from the pre-existing WikiAI WordPress→GitHub mirror**. The WordPress domain is canonical.

- Hugging Face Dataset: https://huggingface.co/datasets/wikiaihu/entity-lab
- Entity Lab Space (separate): https://huggingface.co/spaces/wikiaihu/entity-lab
- Organization profile card Space (separate): https://huggingface.co/spaces/wikiaihu/README
- Canonical editorial site: https://www.wikiai.hu/
- Original dataset DOI, revision `257860c`: https://doi.org/10.57967/hf/11200

## Published content

`dataset/` is a **curated public projection** of 78 linked editorial records from the WordPress source and its versioned GitHub snapshots: 17 business profiles, 9 WikiAI documents, 4 identity records, 3 editor-authored DOI publications, 20 public FAQs, 14 portfolio reference links and 10 public article links, plus one full, privacy-redacted expert dossier and 118-node personal JSON-LD graph. A separate compact public JSON-LD graph is included.

Changes to `dataset/` trigger `.github/workflows/publish.yml`. It validates inputs then pushes to the Hugging Face dataset using Trusted Publisher OIDC (no stored Hugging Face API token).

`organization-card/README.md` is the cleaned Hugging Face **organization-card Space** content, not a dataset card. The separate `publish-organization.yml` workflow publishes to `spaces/wikiaihu/README` using its dedicated Trusted Publisher OIDC configuration. It runs when the organization-card source or its workflow changes on `main`, or by manual dispatch.

## WikiAI Schema Peek — separate software demonstration

The [WikiAI Schema Peek Space](https://huggingface.co/spaces/wikiaihu/wikiai-schema-peek) is an independent static browser-based application in the WikiAI.hu technical ecosystem, separate from the Entity Lab dataset, the Entity Lab Space and the organization-card Space.

Its `schema-peek-space/` source uses the pinned 1.1.0 JSON-LD inspection engine and adapted Schema.org 30.1 vocabulary. It analyzes user-pasted JSON-LD locally in the browser; it does not fetch the supplied website or inspect the current tab. The [Chrome extension](https://chrome.google.com/webstore/detail/glegjhmdanhbloojggfdphgohgfmmheh) is the separate installable edition.

- [Official software documentation](https://www.wikiai.hu/wikiai-schema-peek/)
- [Chrome extension source, tests and license](https://github.com/WikiAI-hu/wikiai-schema-peek)
- [Product Hunt — public launch, 27 November 2026](https://www.producthunt.com/products/wikiai-schema-peek?launch=wikiai-schema-peek)
- [English technical article](https://www.wikiai.hu/wikiai-schema-peek-a-practical-json-ld-and-entity-engineering-tool-for-chrome/)
- [Online demo](https://huggingface.co/spaces/wikiaihu/wikiai-schema-peek)
- [Demo source](https://github.com/WikiAI-hu/hf-entity-lab-publisher/tree/main/schema-peek-space)

`publish-schema-peek.yml` validates the pinned inspection-engine blobs, tests and static application metadata, then publishes only `schema-peek-space/` to the dedicated `spaces/wikiaihu/wikiai-schema-peek` OIDC resource. It is triggered by `.github/deploy/schema-peek.request` changes on `main` or manual dispatch. A README-only documentation change does not trigger this deployment. The application is source-available under its project license; the adapted Schema.org vocabulary has a separate CC BY-SA 3.0 license.

**Policy:** no unrelated Google profile identifiers, confidential data, or unrestricted research-method recipes. Preserve the October 22 historical dataset snapshot and its privacy filter; the restored personal domain https://www.varhelyicsanad.hu/ is an active, separate professional reference and must not be globally replaced or treated as defunct. Publisher/author and independent business identity remain distinct. `license: other` is not a blanket licence to train models or reproduce third-party works. DOI assignment alone is not a research endorsement.

Validation: `python3 scripts/validate_dataset.py` and `python3 scripts/validate_demo_pins.py`. The read-only `.github/workflows/validate.yml` runs dataset privacy checks, demo pin verification, syntax and unit tests independently of the OIDC publishing workflows. It does not publish to Hugging Face or request an identity token.

See [Hungarian setup](SETUP-HU.md).

## Professional profile export

The publication includes [the privacy-redacted complete professional Markdown](dataset/profiles/varhelyi-csanad.md), [a source-derived 118-node JSON-LD graph](dataset/graphs/varhelyi-csanad-public.jsonld), and a `person_profiles` JSONL dataset record. Public location is limited to **Hajdúszoboszló, Hungary** for the personal identity; birthday/birthplace, exact address, personal contacts and business IDs are excluded. The [official WikiAI profile](https://www.wikiai.hu/szakertok/varhelyi-csanad/) remains canonical.
