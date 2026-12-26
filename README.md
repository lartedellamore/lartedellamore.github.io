# L'arte dell'amore

The house site: coaching, photography, the atelier. Plain HTML and CSS, no build step needed to serve it.

- `index.html`, `coaching.html`, `photography.html`, `atelier.html`, `letter.html`, `about.html`: the English pages
- `nl/`: the same six pages in Dutch
- `css/site.css`: the design (white, pastel blue and green, sea-green ink, one gold fine line; never black)
- `assets/`: the crest and the fonts (Cormorant Garamond, Inter), hosted here
- `tools/build.py`: all the words live here. Edit, run `python3 tools/build.py`, commit.

## The Letter (parked, option E)
The Letter is off the site for now: no page, no menu link, no room on the home page. Its English and Dutch words are kept in `tools/build.py`. To bring it back, set `SHOW_LETTER = True` there, run `python3 tools/build.py`, commit.

## The intake (coaching page)
Eight sentences on the fields 0 to 7, then a picture of the answers. The wording is in `tools/build.py` under `INTAKE`; the behaviour is in `js/intake.js`. Nothing is stored or sent: the visitor emails the result themselves.

## Put it online
1. Create a public repository `lartedellamore/lartedellamore.com` and upload everything in this folder.
2. Settings, Pages: deploy from branch `main`, folder `/ (root)`.
3. For the domain: rename `CNAME.example` to `CNAME`, then add the DNS records GitHub shows at your domain provider.

## Still to add
- Portfolio photographs: put them in `assets/photos/` and replace each `<span>` inside a `.mount` with an `<img>`.
- Coaching fees and a booking link, once chosen.
- Privacy statement and business details before taking payments.

## The makers wing (`makers/`)
A marketplace wing for ethical craftsmen, added December 2026. Four hand-written pages with their own stylesheet, outside `tools/build.py`:

- `makers/index.html`: the wing's home page, with the waiting list (one email, like the guide)
- `makers/maker.html`: a sample maker page, the seven-part story
- `makers/product.html`: a sample product page
- `makers/studio.html` and `makers/studio.js`: a preview of the Maker Studio, with tabs and a price calculator
- `makers/makers.css`: the same palette and fonts as the house

The three sample pages carry `noindex` and a line saying they are samples. Nothing can be bought here: there is no checkout and nothing is stored or sent.

Still to add before it sells: a marketplace backend that splits each payment, maker terms, the privacy statement, and a Dutch version.
