# L'arte dell'amore

The house site: coaching, photography, the atelier. Plain HTML and CSS, no build step needed to serve it.

- `index.html`, `coaching.html`, `photography.html`, `atelier.html`, `letter.html`, `about.html`: the English pages
- `nl/`: the same six pages in Dutch
- `css/site.css`: the design (white, pastel blue and green, sea-green ink, one gold fine line; never black)
- `assets/`: the crest and the fonts (Cinzel for headings, EB Garamond for reading; SIL Open Font License), hosted here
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
