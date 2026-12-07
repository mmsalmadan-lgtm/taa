# Builds the public site — every page one self-contained HTML file (inline CSS/JS), shared header/footer written once here.
# Usage:
#   python3 build.py <repo root> --live   the live site (owner, 3 Dec 2026): / structure/ finishing/ about/ join/ contact/ + 404.html,
#                                          robots.txt, sitemap.xml; stamps the same menu and footer into price/ and store/.
#                                          No demo pictures and no projects pages until real ones exist.
#   python3 build.py <out dir>            the review templates with demo pictures (img/, marked «صورة تجريبية») and the
#                                          projects pages, noindex — for trying a section before it goes live.
import os, re, sys
OUT = sys.argv[1]
LIVE = "--live" in sys.argv[2:]
SITE = "https://taaa.sa"
# live URL of each template page (the review templates keep their file names)
URL = {"index.html": "/", "services-structure.html": "/structure/", "services-finishing.html": "/finishing/",
       "about.html": "/about/", "join.html": "/join/", "contact.html": "/contact/", "price.html": "/price/",
       "privacy.html": "/privacy/"}
os.makedirs(OUT, exist_ok=True)

CSS = r"""@font-face{font-family:"SAR";src:url(data:font/woff2;base64,d09GMgABAAAAAAT0AA0AAAAAC2QAAASeAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAP0ZGVE0cGhgGYACCZhEICocEhXcLGgABNgIkAzAEIAWHLgeBBRvVCSCOwnEvSojJ5ORhKiWep9/bPPc32mdnUaW+wXeJKlVIJCg8CIfcQWViVHSETJeZqNqErgZPp/28VaAy13pTkXvNQZv4IHCbHD9In+dyevP5Cfy7K+slmC3ybGwuLx2T18L1PKA2pnPbFCvQCdbLLSJq0N0AB31thACv29f9APD1k6ZUJ0tAD4aoQDO8bhmyFC1UI+oCuAO15AO2Q8G5MwSqDefwClCi9Be6wX9nQPsMEKAeA1AQUIMaLCGACzQCljAqQE+OwoCjcu0D6kv8/x/sl6sfkIpP/3/9/WpgdgoEQAeYoIR0QACkAlSghuJ31w3LAXyr/P+vAvSAOTCAzAK5B6CBQzRNhcGgGoYLL+dYrlnFKgu9iOcEj646uXaI2W3sJ9lTI4EetCRQAgulmH6SYMZBziQb1xBipCaQaS6l0vWRWr1q1aFDnTA52r1fr8fUTpXKWvLQ4KnSwb0+PppFHxtVC1at2uXrO9JOSIUWTzV+QWdXLT0K2uhG0jpJEiZs6WjSR9KuG9Zv1u+P2q1UujpcsT1L3dNzqhQszNevVtPHSYnHKlXoGEWtDpi6yX/duUgVJGGvzwIypcpt/Ni4Jly1atcq32n6zc+V4+ld7k6gz53h7vgOHLKN10L3KkUS7kouYUcPhGVony1zOi//ctkTdm/3kAqubk+P0MptoSFlXH1d5ZyIwuAyWX7+z+picypWzAjs1xCbVaGJLgqt5qqbqg/Y6ntEjm76aneF9Yjvano5HXrdrjSkllfHmVOk+o/IY8O89mBNc9Lbwcoe28z7DRmFzSmN4wbrT5X+B/E2SdMQn2S1PFaUu1OkJfIXKxVt+w1pFa2xjdll47yrvsvczl7/4ETotcmj56Zkzxs3b+7w0ZMNx9wX7srQ8rIsghhH+yj839cG7rwS/FVUQnWXgYUdjUP+HL5C8fybvBJ6ZQRWMKOhfsi7ZqHZEz4e3TZxMtEqXR8kGN0n/5/a9jk9IKKiFlmPtlWvYKy8rF34efCtxR9snP0uNWnu7Jj8kj9HHV1INdJDNT2jhozoFXwqYPLE+VjfWDBpsq7FUrJmU3brXPVwppI6gm8PCAjcX9RU3FdX8KtcJcczkIBc+4K9C8ZdxNPL/LtD9KcF19fLgOpBtODVPMNO+5d0/C2p2BEBPefddskgYA8Aa9mMABgKQwChUg9RkbGjprcJDW9v0SJ+QccrQRhDkk6Os7mYoEtPTCIZQk6xo9ALyCFMI3lIDtjnGFLlm9EzZJUcNNIoAAUACL10ULSMoCUYAkaUk2BRfgAnwm+QoZJMytlMKIQkH0pUBpAqdhjUMjIGGlTuklr2MTzoI92UJ23+wONVGmQ40WC8UgM5iCwsRBYopXLQcHEwXzrQIVosogW4IRrFwqmv4ZzGEQ2Em8tRFmff4c5x4kDgmpXdKAOJhsMnRWOAIg8/SVZ+YGXZ5ee18vMkZYbYopod2PHxMh22lbggxy4aiTp8UzunkRxGMUliNsQgyayTKk8k+l05RzpGmT7YjNb5FSWKKTxHRVTCPj0ISoRIUaJDEZowhCWctufXnHPwkJG/e0pZDQA=) format("woff2");font-weight:100 500;unicode-range:U+20C1}

:root{--success:#1e6b34;--success-soft:#e6f4ea;--success-line:#9fd1ad;--success-bg:#f3faf5;--warn:#6b4e00;--warn-soft:#fff4d6;--on-dark:#fff;--on-dark-2:rgb(255 255 255/.8);--on-dark-3:rgb(255 255 255/.5);--line-on-dark:rgb(255 255 255/.15);--fill-on-dark:rgb(255 255 255/.08);--scrim-1:rgb(18 23 33/.9);--scrim-2:rgb(18 23 33/.55);--scrim-3:rgb(18 23 33/.35);--scrim-4:rgb(18 23 33/.1);--bg:#fff;--surface:#fff;--text:#1d2533;--muted:#5a6270;--primary:#c62026;--primary-dk:#a51b20;--primary-soft:#fbeaea;--surface-2:#f1f2f4;--fs-sm:14px;--fs-body:16px;--fs-lede:18px;--fs-title:20px;--fs-display:clamp(30px,3.2vw,44px);--fs-head:clamp(24px,2.4vw,32px);--s-1:4px;--s-2:8px;--s-4:16px;--s-6:24px;--s-8:32px;--s-10:40px;--s-12:48px;--s-14:56px;--s-16:64px;--s-18:72px;--s-20:80px;--s-21:84px;--s-28:112px;--s-42:168px;--s-50:200px;--r-xs:4px;--r-sm:8px;--r-md:calc(var(--r-sm) + var(--s-4));--r-lg:calc(var(--r-sm) + var(--s-6));--r-pill:999px;--sh-1:0 1px 2px rgb(29 37 51/.08),0 8px 24px rgb(29 37 51/.08);--sh-2:0 1px 2px rgb(29 37 51/.08),0 12px 32px rgb(29 37 51/.12);--sh-3:0 2px 4px rgb(29 37 51/.08),0 24px 48px rgb(29 37 51/.16);--navy:#1d2533;--navy-2:#252f41;
--line:#e3e5e9;--line-2:#d0d3d9;--wrap:1240px;--ease:cubic-bezier(.2,.8,.2,1);--f:-apple-system,BlinkMacSystemFont,"IBM Plex Sans Arabic",system-ui,"Segoe UI",sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;font-family:var(--f);color:var(--text);background:var(--bg);font-size:var(--fs-body);line-height:1.7;overflow-x:hidden}
img{max-width:100%;display:block}a{color:inherit}.wrap{max-width:var(--wrap);margin:0 auto;padding:0 var(--s-8)}
.ltr{direction:ltr;unicode-bidi:isolate}:focus-visible{outline:2px solid var(--primary);outline-offset:3px;border-radius:var(--r-xs)}
.skip{position:absolute;inset-inline-start:16px;top:-60px;background:var(--surface);color:var(--navy);padding:var(--s-2) var(--s-4);border-radius:var(--r-sm);z-index:100}.skip:focus{top:12px}
.preview{background:var(--warn-soft);color:var(--warn);font-size:var(--fs-body);line-height:21px;height:33px;text-align:center;padding:var(--s-2) var(--s-4);position:relative;z-index:60;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* header: transparent over a hero photo, white once scrolled or on pages without a hero */
.top{position:fixed;top:0;inset-inline:0;z-index:50;transition:background .25s,box-shadow .25s,color .25s;color:var(--on-dark)}
.has-preview .top{top:33px}
.top.solid,.top.scrolled{background:var(--surface);color:var(--text);box-shadow:var(--sh-1)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:var(--s-6);height:84px}
.logo{display:block;position:relative;height:50px;width:73px}
.logo img{position:absolute;inset:0;height:50px;width:auto;transition:opacity .25s}
.logo .lw{opacity:1}.logo .ln{opacity:0}
.top.solid .logo .lw,.top.scrolled .logo .lw{opacity:0}.top.solid .logo .ln,.top.scrolled .logo .ln{opacity:1}
.nav{display:flex;align-items:center;gap:var(--s-1)}
.nav a{text-decoration:none;font-size:var(--fs-body);font-weight:400;padding:var(--s-2) var(--s-4);border-radius:var(--r-sm);opacity:.92}
.nav a:hover,.nav a[aria-current=page]{opacity:1;background:var(--line-on-dark)}
.top.solid .nav a:hover,.top.scrolled .nav a:hover,.top.solid .nav a[aria-current=page],.top.scrolled .nav a[aria-current=page]{background:var(--surface-2)}
.nav .cta{background:var(--primary);color:var(--on-dark)!important;padding:var(--s-2) var(--s-6);margin-inline-start:var(--s-2);opacity:1}
.nav .cta:hover{background:var(--primary-dk)!important}
.nav .wa{display:none}
.menu-btn{display:none;width:46px;height:46px;border:1px solid currentColor;border-radius:var(--r-sm);background:transparent;color:inherit;align-items:center;justify-content:center;cursor:pointer;opacity:.85}
.menu-btn span,.menu-btn span::before,.menu-btn span::after{display:block;width:18px;height:2px;background:currentColor;position:relative;content:""}
.menu-btn span::before{position:absolute;top:-6px}.menu-btn span::after{position:absolute;top:6px}
@media (max-width:1040px){.menu-btn{display:flex}
.nav{position:fixed;inset:84px 0 auto 0;flex-direction:column;align-items:stretch;gap:0;background:var(--surface);color:var(--text);padding:var(--s-2) var(--s-8) var(--s-6);box-shadow:var(--sh-2);opacity:0;pointer-events:none;transform:translateY(-8px);transition:opacity .18s,transform .18s var(--ease)}
.has-preview .nav{top:117px}
.nav.open{opacity:1;pointer-events:auto;transform:none}.nav a{padding:var(--s-4) var(--s-1);border-bottom:1px solid var(--line);border-radius:0;font-size:var(--fs-body)}
.nav .cta{margin:var(--s-4) 0 0;text-align:center;border-radius:var(--r-sm);border:0}
.nav .wa{display:block}
.nav.open{box-shadow:var(--sh-2),0 0 0 100vmax var(--scrim-2)}}
/* hero with photo */
.hero{position:relative;min-height:min(78vh,720px);display:flex;align-items:flex-end;color:var(--on-dark);background:var(--navy)}
.hero.short{min-height:min(50vh,440px)}
.hero>.ph{position:absolute;inset:0;margin:0}.hero>.ph[data-demo]::after{top:auto;bottom:16px}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,var(--scrim-1) 0%,var(--scrim-3) 45%,var(--scrim-2) 100%)}
.hero .wrap{position:relative;z-index:1;width:100%;padding-bottom:var(--s-14)}
.crumb{font-size:var(--fs-sm);opacity:.8;margin:0 0 var(--s-4)}.crumb a{text-decoration:none}.crumb a:hover{text-decoration:underline}
.hero h1{font-size:var(--fs-display);line-height:1.25;font-weight:700;margin:0 0 var(--s-6);max-width:14em;letter-spacing:-.5px}
.hero.short h1{font-size:var(--fs-display)}
.hero p.lede{font-size:var(--fs-lede);line-height:1.7;opacity:.88;max-width:36em;margin:0 0 var(--s-8);font-weight:400}
.btns{display:flex;flex-wrap:wrap;gap:var(--s-4)}
.btn{display:inline-flex;align-items:center;gap:var(--s-2);text-decoration:none;font-weight:600;font-size:var(--fs-body);padding:var(--s-4) var(--s-6);border-radius:var(--r-sm);border:1.5px solid transparent;transition:background .15s,transform .15s var(--ease),border-color .15s;cursor:pointer;font-family:inherit}
.btn:active{transform:scale(.97)}.btn svg{width:18px;height:18px;flex:none}
.btn.red{background:var(--primary);color:var(--on-dark)}.btn.red:hover{background:var(--primary-dk)}
.btn.line{border-color:var(--on-dark-3);color:var(--on-dark)}.btn.line:hover{border-color:var(--on-dark);background:var(--fill-on-dark)}
.btn.navy{background:var(--navy);color:var(--on-dark)}.btn.navy:hover{background:var(--navy-2)}
.btn.ghost{border-color:var(--line-2);color:var(--text)}.btn.ghost:hover{border-color:var(--text)}
.more{display:inline-flex;align-items:center;gap:var(--s-2);font-weight:600;text-decoration:none;color:var(--primary)}
.more svg{width:18px;height:18px;transition:transform .2s var(--ease)}.more:hover svg{transform:translateX(-4px)}
/* demo-photo badge on figures */
.ph{position:relative;overflow:hidden;background:var(--surface-2)}
.ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s var(--ease)}
.ph[data-demo]::after{content:"صورة تجريبية";position:absolute;top:12px;inset-inline-start:12px;background:var(--scrim-2);color:var(--on-dark);font-size:var(--fs-sm);padding:var(--s-1) var(--s-2);border-radius:var(--r-xs)}
/* sections */
section{padding:var(--s-20) 0;scroll-margin-top:var(--s-21)}
.eyebrow{display:flex;align-items:center;gap:var(--s-2);color:var(--primary);font-weight:600;font-size:var(--fs-sm);margin:0 0 var(--s-4)}
.eyebrow::before{content:"";width:22px;height:3px;background:var(--primary);border-radius:var(--r-xs)}
h2.big{font-size:var(--fs-head);line-height:1.25;font-weight:700;margin:0;letter-spacing:-.3px}
.head{display:grid;grid-template-columns:1fr 1.1fr;gap:var(--s-12);align-items:end;margin-bottom:var(--s-10)}
.head p{margin:0;color:var(--muted);font-size:var(--fs-body);max-width:38em}
.head.c{grid-template-columns:1fr auto}
.dark{background:var(--navy);color:var(--on-dark)}.dark .head p,.dark p.mut{color:var(--on-dark-2)}
.grey{background:var(--surface-2)}
@media (max-width:1040px){section{padding:var(--s-16) 0}.head,.head.c{grid-template-columns:1fr;gap:var(--s-4);margin-bottom:var(--s-10)}}
/* paths strip under the home hero */
.paths{background:var(--navy);color:var(--on-dark)}
.paths .wrap{display:grid;grid-template-columns:auto 1fr 1fr 1fr;align-items:stretch}
.paths h2{font-size:var(--fs-body);font-weight:600;opacity:.7;margin:0;padding:var(--s-8) 0;padding-inline-end:var(--s-8);align-self:center}
.path{display:flex;flex-direction:column;gap:var(--s-1);padding:var(--s-8) var(--s-8);text-decoration:none;border-inline-start:1px solid var(--line-on-dark);transition:background .2s}
.path:hover{background:var(--navy-2)}.path b{font-size:var(--fs-title);font-weight:600;display:flex;justify-content:space-between;gap:var(--s-2);align-items:center}
.path b svg{width:20px;height:20px;stroke:var(--primary);fill:none;stroke-width:2;flex:none;transition:transform .2s var(--ease)}.path:hover b svg{transform:translateX(-4px)}
.path span{font-size:var(--fs-body);opacity:.7;line-height:1.7}
@media (max-width:1040px){.paths .wrap{grid-template-columns:1fr;padding:0}.paths h2{padding:var(--s-6) var(--s-8) var(--s-2)}.path{border-inline-start:0;border-top:1px solid var(--line-on-dark)}}
/* split: big image + text */
.split{display:grid;grid-template-columns:1fr 1fr;gap:var(--s-16);align-items:center}
.split .ph{aspect-ratio:4/3;border-radius:var(--r-sm)}
.split.rev .ph{order:2}
.split h2,.split h3{font-size:var(--fs-head);line-height:1.25;margin:0 0 var(--s-4);font-weight:700}
.split p{color:var(--muted);margin:0 0 var(--s-6)}
@media (max-width:1040px){.split{grid-template-columns:1fr;gap:var(--s-8)}.split.rev .ph{order:0}}
/* facts */
.facts{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--line)}
.dark .facts{border-color:var(--line-on-dark)}
.fact{padding:var(--s-8) var(--s-6) 0 0;border-inline-start:1px solid var(--line)}.dark .fact{border-color:var(--line-on-dark)}
.fact:first-child{border-inline-start:0;padding-inline-start:0}
.fact b{display:block;font-size:var(--fs-display);font-weight:700;line-height:1.25}
.fact b small{font-size:var(--fs-sm);font-weight:600;opacity:.7}
.fact span{display:block;margin-top:var(--s-2);opacity:.75;font-size:var(--fs-body);line-height:1.7;padding-inline-end:var(--s-4)}
@media (max-width:900px){.facts{grid-template-columns:1fr 1fr;row-gap:var(--s-8)}.fact:nth-child(3){border-inline-start:0;padding-inline-start:0}}
@media (max-width:520px){.facts{grid-template-columns:1fr}.fact{border-inline-start:0!important;padding-inline-start:0!important}}
/* project cards */
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s-8)}
.pcard{text-decoration:none;display:flex;flex-direction:column;gap:var(--s-4)}
.pcard .ph{aspect-ratio:3/2;border-radius:var(--r-sm)}.pcard:hover .ph img{transform:scale(1.04)}
.pcard .meta{display:flex;gap:var(--s-2);flex-wrap:wrap}
.chip{font-size:var(--fs-sm);font-weight:600;padding:var(--s-1) var(--s-2);border-radius:var(--r-pill);background:var(--surface-2);color:var(--text)}
.chip.red{background:var(--primary-soft);color:var(--primary)}
.pcard h3{font-size:var(--fs-title);margin:0;font-weight:600;line-height:1.4}
.pcard p{margin:0;color:var(--muted);font-size:var(--fs-body)}
@media (max-width:1040px){.cards{grid-template-columns:1fr 1fr;gap:var(--s-6)}}@media (max-width:620px){.cards{grid-template-columns:1fr}}
.filters{display:flex;gap:var(--s-2);flex-wrap:wrap;margin-bottom:var(--s-8)}
.filters button{font:inherit;font-size:var(--fs-body);font-weight:600;padding:var(--s-2) var(--s-4);border-radius:var(--r-pill);border:1.5px solid var(--line-2);background:var(--surface);cursor:pointer}
.filters button[aria-pressed=true]{background:var(--navy);border-color:var(--navy);color:var(--on-dark)}
/* service tiles */
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:var(--s-8)}
.tile{position:relative;display:block;min-height:520px;border-radius:var(--r-sm);overflow:hidden;color:var(--on-dark);text-decoration:none}
.tile .ph{position:absolute;inset:0}.tile:hover .ph img{transform:scale(1.04)}
.tile::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,var(--scrim-1),var(--scrim-4) 60%)}
.tile .in{position:absolute;inset:auto 0 0 0;padding:var(--s-10);z-index:1}
.tile h3{font-size:var(--fs-head);margin:0 0 var(--s-2);font-weight:700}
.tile p{margin:0 0 var(--s-4);opacity:.85;max-width:30em}
.tile .more{color:var(--on-dark)}
@media (max-width:900px){.tiles{grid-template-columns:1fr}.tile{min-height:420px}.tile .in{padding:var(--s-6)}}
/* commitments */
.commit{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border-top:1px solid var(--line-2)}
.commit div{padding:var(--s-8) var(--s-6) 0 0;border-inline-start:1px solid var(--line-2)}.commit div:first-child{border-inline-start:0;padding-inline-start:0}
.commit h3{font-size:var(--fs-title);margin:0 0 var(--s-2);font-weight:600;display:flex;gap:var(--s-2);align-items:center}
.commit h3::before{content:"";width:10px;height:10px;border-radius:var(--r-xs);background:var(--primary)}
.commit p{margin:0;color:var(--muted);font-size:var(--fs-body);line-height:1.7;padding-inline-end:var(--s-4)}
.dark .commit,.dark .commit div{border-color:var(--line-on-dark)}.dark .commit p{color:var(--on-dark-2)}
/* quality steps (home) */
.qa{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s-6)}
.qa li{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-lg);padding:var(--s-6);display:grid;gap:var(--s-2);align-content:start}
.qa small{color:var(--primary);font-weight:600;font-size:var(--fs-sm)}
.qa h3{font-size:var(--fs-title);margin:0;line-height:1.4}
.qa p{margin:0;color:var(--muted)}
@media (min-width:1041px){.commit.c3{grid-template-columns:repeat(3,1fr)}}
/* two same-colour sections in a row keep a visible break */
.grey+.grey,section:not([class])+section:not([class]){border-top:1px solid var(--line)}
/* «خطوط المخطط» (owner 3 Dec 2026): faint vertical guide lines on the content grid, like a drawing sheet; behind the content, light sections only */
section:not(.hero):not(.band),.paths{background-image:repeating-linear-gradient(90deg,var(--gline) 0 1px,transparent 1px 25%),linear-gradient(90deg,transparent calc(100% - 1px),var(--gline) 0);background-size:calc(min(var(--wrap),100%) - 2*var(--s-8)) 100%;background-position:center top;background-repeat:no-repeat}
:root{--gline:rgb(29 37 51/.055)}
@media (max-width:620px){section:not(.hero):not(.band),.paths{background-image:none}}
/* the quality section: the steps beside a drawn phone with the inspection chat (illustration, not a screenshot of a real project) */
.qa-wrap{display:grid;grid-template-columns:1fr 340px;gap:var(--s-12);align-items:start}
.qa-wrap .qa{grid-template-columns:1fr 1fr}
.phone{margin:0;position:sticky;top:110px}
.phone .dev{background:var(--navy);border-radius:36px;padding:12px;box-shadow:var(--sh-2)}
.phone .scr{background:#efeae2;border-radius:26px;overflow:hidden;min-height:560px;display:flex;flex-direction:column}
.phone .hd{background:var(--navy);color:var(--on-dark);padding:var(--s-2) var(--s-4) var(--s-4);display:flex;gap:var(--s-2);align-items:center;font-size:var(--fs-sm)}
.phone .hd i{width:32px;height:32px;border-radius:50%;background:var(--primary);display:inline-flex;align-items:center;justify-content:center;font-style:normal;font-weight:700}
.phone .hd small{display:block;opacity:.7;font-size:12px}
.phone .chat{padding:var(--s-4) var(--s-2);display:grid;gap:var(--s-2);font-size:14px;line-height:1.6}
.phone .m{max-width:86%;margin:0;background:var(--surface);border-radius:10px;padding:var(--s-2) var(--s-4);box-shadow:0 1px 1px rgb(0 0 0/.08);justify-self:start}
.phone .m.me{background:#d9fdd3;justify-self:end}
.phone .m b{display:block}.phone .m .lim{color:var(--muted)}
.phone .m .bt{display:block;margin:var(--s-2) calc(-1*var(--s-4)) calc(-1*var(--s-2));border-top:1px solid var(--line);text-align:center;color:#02618c;padding:var(--s-1) 0}
.phone figcaption{font-size:var(--fs-sm);color:var(--muted);text-align:center;margin-top:var(--s-4)}
@media (max-width:1040px){.qa-wrap{grid-template-columns:1fr}.phone{position:static;max-width:340px;margin:0 auto;width:100%}}
@media (max-width:620px){.qa-wrap .qa{grid-template-columns:1fr}}
/* photo slots: a real photo appears only when its file is in assets/photos/ (see photo() in build.py) */
.shot{margin:0;border-radius:var(--r-lg);overflow:hidden;background:var(--surface-2)}.shot img{width:100%;height:100%;object-fit:cover}
.hero>.shot{position:absolute;inset:0;border-radius:0}
@media (max-width:1040px){.qa{grid-template-columns:1fr 1fr}}@media (max-width:620px){.qa{grid-template-columns:1fr}}
@media (max-width:1040px){.commit{grid-template-columns:1fr 1fr;row-gap:var(--s-8)}.commit div:nth-child(3){border-inline-start:0;padding-inline-start:0}}
@media (max-width:620px){.commit{grid-template-columns:1fr}.commit div{border-inline-start:0!important;padding-inline-start:0!important}}
/* steps */
.rail{display:grid;grid-template-columns:repeat(6,1fr);list-style:none;margin:0;padding:0;position:relative}
.rail::before{content:"";position:absolute;top:27px;inset-inline:0;height:2px;background:var(--line)}
.rail li{position:relative;padding-inline-end:var(--s-6)}
.rail .dot{width:56px;height:56px;border-radius:50%;background:var(--surface);border:2px solid var(--line-2);display:grid;place-items:center;position:relative;z-index:1;margin-bottom:var(--s-6);font-weight:700;color:var(--navy);font-size:var(--fs-body)}
.grey .rail .dot{background:var(--surface-2)}
.rail li.gate .dot{border-color:var(--primary);color:var(--primary)}
.rail b{display:block;font-size:var(--fs-body);font-weight:600;margin-bottom:var(--s-2);line-height:1.4}.rail span{display:block;color:var(--muted);font-size:var(--fs-body);line-height:1.7}
.rail em{display:inline-block;margin-top:var(--s-2);font-style:normal;font-size:var(--fs-sm);font-weight:600;color:var(--primary);background:var(--primary-soft);border-radius:var(--r-xs);padding:var(--s-1) var(--s-2)}
@media (max-width:1040px){.rail{grid-template-columns:1fr;gap:var(--s-6)}.rail::before{top:0;bottom:0;inset-inline-start:27px;inset-inline-end:auto;width:2px;height:auto}.rail li{display:grid;grid-template-columns:56px 1fr;gap:var(--s-4);padding:0}.rail .dot{margin:0}}
/* packages */
.fpks .aj{display:none}.fpks.ajyal .aj{display:list-item}.fpks.ajyal .gn{display:none}
.pkgs{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s-6)}
.pkg{border:1px solid var(--line);border-radius:var(--r-lg);padding:var(--s-6);box-shadow:var(--sh-1);display:flex;flex-direction:column;gap:var(--s-4);background:var(--surface);position:relative}
.pkg.hl{border-color:var(--navy)}.pkg.hl::before{content:"";position:absolute;inset:-1px;border-radius:var(--r-lg);background:linear-gradient(to left,var(--navy) 0 70%,var(--primary) 70% 100%) top/100% 4px no-repeat;pointer-events:none}
.pkg small{color:var(--primary);font-weight:600;font-size:var(--fs-body)}.pkg h3{font-size:var(--fs-title);margin:0;line-height:1.4}
.pkg p{margin:0;color:var(--muted);font-size:var(--fs-body)}
.ticks{list-style:none;margin:0;padding:0;display:grid;gap:var(--s-2)}
.ticks li{display:grid;grid-template-columns:18px 1fr;gap:var(--s-2);line-height:1.7;font-size:var(--fs-body)}
.ticks li::before{content:"";width:9px;height:9px;margin-top:var(--s-2);border-radius:var(--r-xs);background:var(--primary)}
.dark .ticks li{color:var(--on-dark-2)}
@media (max-width:1040px){.pkgs{grid-template-columns:1fr}}
.pkgs.five{grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:var(--s-4)}
.pkg .ex{font-size:var(--fs-sm)}
.trades{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s-6)}
.trade{border-top:3px solid var(--navy);padding-top:var(--s-4)}.trade h3{font-size:var(--fs-title);margin:0 0 var(--s-2)}.trade p{margin:0;color:var(--muted);font-size:var(--fs-body);line-height:1.7}
.trade .unit{display:inline-block;margin-top:var(--s-2);font-size:var(--fs-sm);font-weight:600;color:var(--primary)}
@media (max-width:1040px){.trades{grid-template-columns:1fr 1fr}}@media (max-width:520px){.trades{grid-template-columns:1fr}}
/* faq */
.faq{border-top:1px solid var(--line)}
.assure{margin:var(--s-4) 0 0;font-size:var(--fs-sm);opacity:.85;line-height:1.7}.band .assure{opacity:1}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:var(--s-4);padding:var(--s-4) 0;font-size:var(--fs-lede);font-weight:600}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-size:var(--fs-title);line-height:1;color:var(--primary);font-weight:400;transition:transform .2s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq details p{margin:0 0 var(--s-6);color:var(--muted);max-width:52em}
/* project page */
.pfacts{display:grid;grid-template-columns:repeat(5,1fr);border:1px solid var(--line);border-radius:var(--r-lg);overflow:hidden}
.pfacts div{padding:var(--s-6) var(--s-6);border-inline-start:1px solid var(--line)}.pfacts div:first-child{border-inline-start:0}
.pfacts small{display:block;color:var(--muted);font-size:var(--fs-body)}.pfacts b{font-size:var(--fs-title);font-weight:600}
@media (max-width:900px){.pfacts{grid-template-columns:1fr 1fr}.pfacts div{border-inline-start:0;border-top:1px solid var(--line)}}
.gallery{display:grid;grid-template-columns:2fr 1fr 1fr;grid-auto-rows:260px;gap:var(--s-4)}
.gallery .ph{border-radius:var(--r-sm)}.gallery .ph:first-child{grid-row:span 2}
@media (max-width:900px){.gallery{grid-template-columns:1fr 1fr;grid-auto-rows:180px}.gallery .ph:first-child{grid-column:span 2}}
.prose{max-width:46em}.prose p{color:var(--text)}
/* CTA band */
.band{background:var(--primary);color:var(--on-dark);padding:var(--s-18) 0}
.band .wrap{display:flex;justify-content:space-between;align-items:center;gap:var(--s-8);flex-wrap:wrap}
.band h2{font-size:var(--fs-head);margin:0;line-height:1.25;font-weight:700;max-width:18em}
.band .btn{background:var(--surface);color:var(--primary)}.band .btn:hover{background:var(--primary-soft)}
.band .btn.wa{background:transparent;color:var(--on-dark);border-color:var(--on-dark-3)}.band .btn.wa:hover{border-color:var(--on-dark);background:var(--fill-on-dark)}
/* forms */
form.ask{background:var(--surface);border-radius:var(--r-lg);padding:var(--s-6);box-shadow:var(--sh-1);border:1px solid var(--line);display:grid;gap:var(--s-4)}
.field{display:grid;gap:var(--s-2)}.field label,.field legend{font-weight:600;font-size:var(--fs-body);padding:0}
.field input,.field select,.field textarea{font:inherit;font-size:var(--fs-body);padding:var(--s-2) var(--s-4);min-height:48px;border:1.5px solid var(--line-2);border-radius:var(--r-sm);background:var(--surface);color:var(--text);width:100%}
.field input[type=radio],.field input[type=checkbox]{min-height:0;padding:0}
.field textarea{min-height:110px;resize:vertical}
.field input:focus,.field select:focus,.field textarea:focus{outline:none;border-color:var(--navy)}
fieldset.field{border:0;margin:0;padding:0}
.seg{display:flex;flex-wrap:wrap;gap:var(--s-2)}.seg label{position:relative}.seg input{position:absolute;opacity:0;inset:0;cursor:pointer}
.seg span{display:inline-block;padding:var(--s-2) var(--s-4);border:1.5px solid var(--line-2);border-radius:var(--r-pill);font-weight:600;font-size:var(--fs-body);cursor:pointer}
.seg input:checked+span{background:var(--navy);border-color:var(--navy);color:var(--on-dark)}.seg input:focus-visible+span{outline:2px solid var(--primary);outline-offset:2px}
.fine{font-size:var(--fs-sm);color:var(--muted);margin:0}
.contact-grid{display:grid;grid-template-columns:1.1fr .9fr;gap:var(--s-8);align-items:start}
.info{display:grid;gap:var(--s-4)}
.info a,.info div{display:grid;grid-template-columns:48px 1fr;gap:var(--s-4);align-items:center;padding:var(--s-4);background:var(--surface);border:1px solid var(--line);border-radius:var(--r-md);text-decoration:none}
.info .ic{width:48px;height:48px;border-radius:var(--r-sm);background:var(--surface-2);display:grid;place-items:center}
.info .ic svg{width:22px;height:22px;stroke:var(--navy);fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.info small{display:block;color:var(--muted);font-size:var(--fs-sm);line-height:1.4}.info b{font-weight:600;font-size:var(--fs-body);line-height:1.4}
.map{aspect-ratio:16/10;border-radius:var(--r-sm);overflow:hidden;border:1px solid var(--line)}
@media (max-width:1040px){.contact-grid{grid-template-columns:1fr}form.ask{padding:var(--s-6) var(--s-6)}}
/* page head without photo */
.phead{padding:calc(84px + var(--s-12)) 0 var(--s-12);border-bottom:1px solid var(--line)}
.has-preview .phead{padding-top:var(--s-50)}
.phead h1{font-size:var(--fs-display);line-height:1.25;margin:0 0 var(--s-4);font-weight:700}
.phead p{color:var(--muted);font-size:var(--fs-lede);max-width:38em;margin:0}.phead .crumb{font-size:var(--fs-sm)}

/* pricing tool */
.tool{max-width:820px;margin:0 auto}
.steps{display:flex;gap:var(--s-2);margin:0 0 var(--s-8);padding:0;list-style:none}
.steps li{flex:1;height:4px;border-radius:var(--r-xs);background:var(--line);position:relative}.steps li.on{background:var(--navy)}.steps li.cur{background:var(--primary)}
.steps li span{position:absolute;top:12px;inset-inline-start:0;font-size:var(--fs-sm);color:var(--muted);line-height:1.4;white-space:nowrap}.steps li.cur span,.steps li.on span{color:var(--text)}
.steps{margin-bottom:var(--s-10)}.stepx{margin:0 0 var(--s-6);font-size:var(--fs-sm);color:var(--muted)}
.fpk.hl{border-color:var(--navy)}.fpk .sug{margin-inline-start:var(--s-2);background:var(--navy);color:var(--on-dark);border-radius:var(--r-pill);padding:0 var(--s-2);font-size:var(--fs-sm);font-weight:600}
.sgrp{border:0;margin:0;padding:0;display:grid;gap:var(--s-2)}.sgrp legend{font-weight:600;font-size:var(--fs-body);margin-bottom:var(--s-2);padding:0}
.sopt{position:relative;display:flex;justify-content:space-between;align-items:center;gap:var(--s-4);min-height:56px;padding:var(--s-2) var(--s-4);border:1px solid var(--line-2);border-radius:var(--r-sm);background:var(--surface);cursor:pointer}
.sopt input{position:absolute;opacity:0;inset:0;margin:0;cursor:pointer}.sopt[hidden]{display:none}
.sopt:has(input:checked){border:2px solid var(--navy);padding:calc(var(--s-2) - 1px) calc(var(--s-4) - 1px)}.sopt:has(input:focus-visible){outline:2px solid var(--primary);outline-offset:2px}
.sopt .sn{font-size:var(--fs-body);font-weight:600}.sopt .sd{font-size:var(--fs-sm);color:var(--muted);white-space:nowrap}.sopt:has(input:checked) .sd{color:var(--text)}
.sopt .sar{font-family:"SAR"}
.sups{display:grid;gap:var(--s-4);padding:var(--s-4);border-radius:var(--r-md);background:var(--surface-2)}
.sups{gap:var(--s-2)}.sups-h{margin-bottom:var(--s-2)}
.sdet{border:1px solid var(--line-2);border-radius:var(--r-sm);background:var(--surface)}
.ssum{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:var(--s-4);min-height:64px;padding:var(--s-2) var(--s-4);cursor:pointer;border-radius:var(--r-sm)}
.ssum::-webkit-details-marker{display:none}.ssum:focus-visible{outline:2px solid var(--primary);outline-offset:2px}
.ssum .sl{display:grid;line-height:1.4}.ssum small{font-size:var(--fs-sm);color:var(--muted)}.ssum b{font-size:var(--fs-body)}
.ssum .sp{display:inline-flex;align-items:center;gap:var(--s-2);font-size:var(--fs-sm);color:var(--muted);white-space:nowrap}
.ssum .sp::after{content:"";width:8px;height:8px;border-left:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);transition:transform .2s}
.sdet[open] .ssum .sp::after{transform:rotate(-45deg)}.sdet[open] .ssum{border-bottom:1px solid var(--line);border-radius:var(--r-sm) var(--r-sm) 0 0}
.sdet .sgrp{padding:var(--s-2) var(--s-4) var(--s-4)}
.trust{list-style:none;margin:var(--s-6) 0 0;padding:0;display:flex;flex-wrap:wrap;gap:var(--s-2)}
.trust li{display:inline-flex;align-items:center;gap:var(--s-2);padding:var(--s-1) var(--s-4);border-radius:var(--r-pill);background:var(--success-soft);color:var(--text);font-size:var(--fs-sm);font-weight:600}
.trust li::before{content:"✓";color:var(--success)}.trust li[hidden]{display:none}
@media (prefers-reduced-motion:reduce){.ssum .sp::after{transition:none}}.sups[hidden]{display:none}
.sups-h{margin:0;display:grid;gap:var(--s-1)}.sups-h b{font-size:var(--fs-body)}.sups-h span{font-size:var(--fs-sm);color:var(--muted)}
.chipq label[hidden],fieldset.chipq[hidden]{display:none}
.fit{display:grid;gap:var(--s-6);margin:0 0 var(--s-8)}#s-spk .rec-why{margin-bottom:var(--s-6)}
.chipq{border:0;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:var(--s-2)}.chipq legend{font-weight:600;font-size:var(--fs-body);margin-bottom:var(--s-2);padding:0}
.chipq label{position:relative}.chipq input{position:absolute;opacity:0;inset:0;margin:0;cursor:pointer}
.chipq span{display:inline-flex;align-items:center;min-height:44px;padding:var(--s-2) var(--s-4);border:1.5px solid var(--line-2);border-radius:var(--r-pill);font-size:var(--fs-body);background:var(--surface);transition:background .15s,border-color .15s,color .15s}
.chipq input:checked+span{background:var(--navy);border-color:var(--navy);color:var(--on-dark)}.chipq input:focus-visible+span{outline:2px solid var(--primary);outline-offset:3px}
.budget{display:grid;gap:var(--s-2)}.budget label{font-weight:600;font-size:var(--fs-body)}.budget output{font-size:var(--fs-title);font-weight:700;line-height:1.25;color:var(--navy)}
.budget input{width:100%;height:44px;accent-color:var(--primary);margin:0;cursor:pointer}.bud-ends{display:flex;justify-content:space-between;font-size:var(--fs-sm);color:var(--muted)}
#rec-p1[hidden]{display:none}.rec-why{display:grid;gap:var(--s-4);justify-items:start}.rec-why p{margin:0}.rec-why{margin:0;padding:var(--s-4);border-radius:var(--r-md);background:var(--surface-2);font-size:var(--fs-body);line-height:1.7}
.fpk .fitb{margin-inline-start:var(--s-2);border-radius:var(--r-pill);padding:0 var(--s-2);font-size:var(--fs-sm);font-weight:600}
.fpk .fitb.ok{background:var(--success-soft);color:var(--success)}.fpk .fitb.near{background:var(--warn-soft);color:var(--warn)}.fpk .fitb.over{background:var(--surface-2);color:var(--muted)}
.fpk.hl{border-color:var(--navy);border-width:2px;order:-1}.fpk .fitb.rec{background:var(--navy);color:var(--on-dark)}
.fpk .more summary{cursor:pointer;color:var(--navy);font-weight:600;font-size:var(--fs-body);padding:var(--s-2) 0;min-height:44px;display:flex;align-items:center}.fpk .more summary{list-style:none;gap:var(--s-2)}.fpk .more summary::-webkit-details-marker{display:none}.fpk .more summary::after{content:"+";color:var(--primary);font-size:var(--fs-title);line-height:1;transition:transform .2s}.fpk .more[open] summary::after{transform:rotate(45deg)}.fpk .more[open] summary{margin-bottom:var(--s-2)}.fpk .more .ex{margin-top:var(--s-2)}
.q h2{font-size:var(--fs-head);line-height:1.4;margin:0 0 var(--s-2);font-weight:700}.q>p{color:var(--muted);margin:0 0 var(--s-6)}
.opts{display:grid;gap:var(--s-4)}
.opt{all:unset;box-sizing:border-box;box-shadow:var(--sh-1);cursor:pointer;display:grid;grid-template-columns:1fr auto;gap:var(--s-1) var(--s-4);align-items:center;padding:var(--s-6) var(--s-6);border:1.5px solid var(--line-2);border-radius:var(--r-lg);background:var(--surface);transition:border-color .15s,background .15s}
.opt:hover{border-color:var(--navy)}.opt:focus-visible{outline:2px solid var(--primary);outline-offset:2px}
.opt b{font-size:var(--fs-title);font-weight:600}.opt span{grid-column:1;color:var(--muted);font-size:var(--fs-body);line-height:1.7}
.opt svg{grid-row:1/span 2;grid-column:2;width:22px;height:22px;stroke:var(--primary);fill:none;stroke-width:2}
.back{all:unset;cursor:pointer;color:var(--muted);font-weight:600;font-size:var(--fs-body);margin-top:var(--s-6);display:inline-block}.back:hover{color:var(--text)}
.fpks{display:grid;gap:var(--s-4);margin-top:var(--s-2)}
.fpk{border:1.5px solid var(--line-2);border-radius:var(--r-lg);padding:var(--s-6);box-shadow:var(--sh-1);background:var(--surface);display:grid;gap:var(--s-2)}
.fpk small{color:var(--primary);font-weight:600;font-size:var(--fs-sm)}.fpk h3{margin:0;font-size:var(--fs-title);line-height:1.4}.fpk .ad{margin:0;color:var(--muted);font-size:var(--fs-body)}
.fpk .ex{margin:0;color:var(--muted);font-size:var(--fs-body);border-top:1px solid var(--line);padding-top:var(--s-2)}
.fpk .btn{justify-content:center;margin-top:var(--s-1)}
.fnote{color:var(--muted);font-size:var(--fs-body);margin:var(--s-4) 0 0}
.cmpb{font:inherit;font-size:var(--fs-body);font-weight:600;color:var(--navy);background:none;border:0;padding:var(--s-2) 0;min-height:44px;cursor:pointer;text-decoration:underline;text-underline-offset:4px;justify-self:start}
.cmpd{border:0;padding:0;width:min(680px,calc(100vw - var(--s-8)));max-height:86vh;border-radius:var(--r-lg);box-shadow:var(--sh-3);background:var(--surface);color:var(--text)}
.cmpd::backdrop{background:var(--scrim-2)}
.cmpd-in{padding:var(--s-6);display:grid;gap:var(--s-4)}.cmpd-h{display:flex;justify-content:space-between;align-items:flex-start;gap:var(--s-4)}.cmpd-h h3{margin:0;font-size:var(--fs-title);line-height:1.3}.cmpd-h p{margin:var(--s-1) 0 0;color:var(--muted);font-size:var(--fs-sm)}
.cmpx{font:inherit;font-size:var(--fs-body);font-weight:600;background:var(--surface-2);border:0;border-radius:var(--r-pill);min-width:44px;min-height:44px;padding:0 var(--s-4);cursor:pointer;color:var(--text)}
.cmpw{overflow-x:auto;margin:0 calc(-1*var(--s-2))}
.cmpt{width:100%;border-collapse:collapse;font-size:var(--fs-sm)}.cmpt th,.cmpt td{padding:var(--s-2);border-bottom:1px solid var(--line);text-align:center;vertical-align:middle}
.cmpt th:first-child,.cmpt td:first-child{text-align:start;min-width:7.5em}.cmpt thead th{font-weight:600;vertical-align:bottom;line-height:1.35}
.cmpt .hl{background:var(--surface-2)}.cmpt thead .hl small{display:block;color:var(--primary);font-weight:600}
.cmpt .y{color:var(--success);font-weight:700;font-size:var(--fs-body)}.cmpt .n{color:var(--muted)}
.cmpt tfoot td{border-bottom:0;padding-top:var(--s-4)}.cmpt tfoot button{font:inherit;font-size:var(--fs-sm);font-weight:600;background:var(--navy);color:var(--on-dark);border:0;border-radius:var(--r-pill);min-height:44px;padding:0 var(--s-4);cursor:pointer;white-space:nowrap}
.cmpc{margin:0;color:var(--muted);font-size:var(--fs-sm);line-height:1.8}.cmpc b{color:var(--text)}
.cfg{position:fixed;inset-inline:0;bottom:0;z-index:60;background:var(--surface);border-top:1px solid var(--line);box-shadow:var(--sh-2);transition:transform .25s ease}
body.has-tk .cfg{bottom:40px}.cfg[hidden]{display:flex;transform:translateY(calc(100% + 40px));visibility:hidden}
.cfg-in{max-width:1120px;margin:0 auto;display:flex;align-items:center;gap:var(--s-4);padding:var(--s-2) var(--s-4);min-height:64px}
.cfg-l{flex:1;min-width:0}.cfg-l small{display:block;color:var(--muted);font-size:var(--fs-sm)}
.cfg-c{list-style:none;margin:var(--s-1) 0 0;padding:0;display:flex;gap:var(--s-2);overflow-x:auto;scrollbar-width:none}.cfg-c::-webkit-scrollbar{display:none}
.cfg-c li{flex:none;background:var(--surface-2);border-radius:var(--r-pill);padding:var(--s-1) var(--s-4);font-size:var(--fs-sm);font-weight:600;white-space:nowrap}
.cfg-c.all{flex-wrap:wrap;overflow:visible;max-height:40vh;overflow-y:auto}
.cfg-c li.mli{padding:0;background:none}.cfg-m{font:inherit;font-size:var(--fs-sm);font-weight:600;color:var(--on-dark);background:var(--navy);border:0;border-radius:var(--r-pill);padding:var(--s-1) var(--s-4);min-height:32px;cursor:pointer}
.cfg-m:focus-visible{outline:2px solid var(--primary);outline-offset:2px}
.cfg-l p{margin:0;font-weight:600}
.cfg-h{flex:none;display:inline-flex;align-items:center;gap:var(--s-2);min-height:44px;padding:0 var(--s-4);border:1.5px solid var(--line-2);border-radius:var(--r-pill);color:var(--text);font-weight:600;text-decoration:none;font-size:var(--fs-sm)}
.cfg-h svg{width:18px;height:18px;stroke:var(--success);fill:none;stroke-width:2}.cfg-h:hover{border-color:var(--navy)}
body.has-cfg{padding-bottom:64px}body.has-cfg.has-tk{padding-bottom:104px}
@media (prefers-reduced-motion:reduce){.cfg{transition:none}}
.cmpt tbody th,.cmpt thead th:first-child,.cmpt tfoot td:first-child{position:sticky;inset-inline-start:0;background:var(--surface);z-index:1}
@media (max-width:600px){.cmpd{width:100vw;max-width:100vw;margin:auto 0 0;border-radius:var(--r-lg) var(--r-lg) 0 0;max-height:90vh}.cmpd-in{padding:var(--s-4)}.cmpw{margin:0}
.cmpt th,.cmpt td{padding:var(--s-2) var(--s-1)}.cmpt th:first-child,.cmpt td:first-child{min-width:6.5em}.cmpt .lg{display:none}}
.chk{display:flex;flex-wrap:wrap;gap:var(--s-2);margin:var(--s-2) 0 var(--s-6)}
.chk label,.matq label{cursor:pointer}.chk input,.matq input{position:absolute;opacity:0;width:1px;height:1px}
.chk span{display:inline-block;padding:var(--s-2) var(--s-4);border:1.5px solid var(--line-2);border-radius:var(--r-pill);font-weight:600;min-height:44px;line-height:22px}
.chk input:checked+span{background:var(--navy);border-color:var(--navy);color:var(--on-dark)}
.chk input:focus-visible+span,.matq input:focus-visible+span{outline:2px solid var(--primary);outline-offset:2px}
.matq{border:0;padding:0;margin:0 0 var(--s-4);display:grid;gap:var(--s-2)}.matq legend{font-weight:600;margin-bottom:var(--s-2)}
.matq span{display:block;padding:var(--s-4) var(--s-4);border:1.5px solid var(--line-2);border-radius:var(--r-sm)}
.matq input:checked+span{border-color:var(--navy);background:var(--surface-2)}
.field[hidden]{display:none}.field input[readonly]{background:var(--surface-2);color:var(--text)}.two-f{display:grid;grid-template-columns:1fr 1fr;gap:var(--s-4);align-items:start}.two-f:has(>[hidden]){grid-template-columns:1fr}.sumc{border:1px solid var(--line);border-radius:var(--r-lg);padding:var(--s-6);margin-bottom:var(--s-6);background:var(--surface-2)}
.sumh{display:flex;justify-content:space-between;align-items:flex-start;gap:var(--s-4)}.sumc small{color:var(--muted);font-size:var(--fs-sm)}.sumc h3{font-size:var(--fs-title);margin:0;line-height:1.4}
.chg{font:inherit;font-size:var(--fs-body);font-weight:600;color:var(--navy);background:none;border:0;padding:var(--s-2) 0;min-height:44px;cursor:pointer;text-decoration:underline;text-underline-offset:4px}
.sumchips{list-style:none;margin:var(--s-4) 0 0;padding:0;display:flex;flex-wrap:wrap;gap:var(--s-2)}.sumchips li{background:var(--surface);border:1px solid var(--line);border-radius:var(--r-pill);padding:var(--s-1) var(--s-4);font-size:var(--fs-sm)}
.askh h3{font-size:var(--fs-title);margin:0;line-height:1.25}.askh p{margin:var(--s-2) 0 0;color:var(--muted)}
.tel{display:flex;border:1.5px solid var(--line-2);border-radius:var(--r-sm);background:var(--surface);overflow:hidden}.tel:focus-within{border-color:var(--navy)}
.tel span{display:flex;align-items:center;padding:0 var(--s-4);background:var(--surface-2);color:var(--muted);font-size:var(--fs-body);border-inline-end:1px solid var(--line)}
.field .tel input{border:0;border-radius:0;letter-spacing:.04em}
.hint{margin:0;font-size:var(--fs-sm);color:var(--muted)}.ferr{margin:0;font-size:var(--fs-sm);font-weight:600;color:var(--primary)}.ferr:empty{display:none}
.field.bad input{border-color:var(--primary)}.field.bad .tel{border-color:var(--primary)}
.addnote summary{cursor:pointer;font-weight:600;color:var(--navy);min-height:44px;display:flex;align-items:center;list-style:none}.addnote summary::-webkit-details-marker{display:none}.addnote[open] summary{margin-bottom:var(--s-2)}.addnote summary::before{content:"+";color:var(--primary);font-size:var(--fs-title);margin-inline-end:var(--s-2)}.addnote[open] summary::before{content:"−"}.chipq.field label{font-weight:400}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.next{list-style:none;margin:0;padding:var(--s-4) 0 0;border-top:1px solid var(--line);display:grid;gap:var(--s-2);counter-reset:n}
.next li{counter-increment:n;display:flex;gap:var(--s-2);align-items:center;font-size:var(--fs-sm);color:var(--text)}.next li::before{content:counter(n);width:24px;height:24px;border-radius:50%;background:var(--navy);color:var(--on-dark);font-size:var(--fs-sm);display:grid;place-items:center;flex:none}
.err{color:var(--primary);font-weight:600;margin:0;min-height:1.6em}
.q [tabindex="-1"]:focus{outline:none}
.drop{display:block;border:2px dashed var(--line-2);border-radius:var(--r-lg);padding:var(--s-8) var(--s-6);text-align:center;cursor:pointer;transition:border-color .15s,background .15s}
.drop:hover,.drop.over{border-color:var(--navy);background:var(--surface-2)}
.drop b{display:block;font-size:var(--fs-body)}.drop span{color:var(--muted);font-size:var(--fs-body)}
.need{display:flex;flex-wrap:wrap;gap:var(--s-2);margin:0 0 var(--s-4);padding:0;list-style:none}
.need li{font-size:var(--fs-body);padding:var(--s-1) var(--s-4);border-radius:var(--r-pill);background:var(--surface-2);color:var(--text)}.need li.ok{background:var(--success-soft);color:var(--success)}
.cnt{display:grid;gap:var(--s-2);margin:0 0 var(--s-4)}.cnt b{font-size:var(--fs-body)}
.slots{list-style:none;margin:0 0 var(--s-4);padding:0;display:grid;gap:var(--s-2)}
.slot{border:1px solid var(--line);border-radius:var(--r-md);padding:var(--s-4);display:grid;gap:var(--s-2);background:var(--surface)}
.slot.ok{border-color:var(--success-line);background:var(--success-bg)}.slot.later{background:var(--surface-2)}.slot.over{border-color:var(--navy)}
.slot-h{display:flex;justify-content:space-between;align-items:center;gap:var(--s-2)}
.slot-h b{font-size:var(--fs-body)}.slot-h small{font-size:var(--fs-sm);color:var(--muted)}.slot.ok .slot-h small{color:var(--success);font-weight:600}
.slot-a{display:flex;flex-wrap:wrap;gap:var(--s-2);align-items:center}
.slot-a label.up{display:inline-flex;align-items:center;min-height:44px;padding:0 var(--s-4);border-radius:var(--r-sm);background:var(--navy);color:var(--on-dark);font-weight:600;font-size:var(--fs-sm);cursor:pointer}
.slot-a label.up:focus-within{outline:2px solid var(--primary);outline-offset:2px}
.slot-a .lt{font:inherit;font-size:var(--fs-sm);background:none;border:0;color:var(--muted);text-decoration:underline;text-underline-offset:4px;min-height:44px;cursor:pointer;padding:0 var(--s-2)}
.slot-a .both{display:flex;gap:var(--s-2);align-items:center;font-size:var(--fs-sm);color:var(--muted)}
.sfiles{list-style:none;margin:0;padding:0;display:grid;gap:var(--s-2)}.sfiles li{display:grid;gap:var(--s-1)}
.sfiles .nm{font-size:var(--fs-sm);overflow-wrap:anywhere}.sfiles .st{font-size:var(--fs-sm);color:var(--muted)}.sfiles .st.bad{color:var(--primary)}.sfiles .st.ok{color:var(--success)}
.files{list-style:none;margin:var(--s-4) 0 0;padding:0;display:grid;gap:var(--s-2)}
.files li{display:grid;grid-template-columns:1fr auto;gap:var(--s-2) var(--s-4);align-items:center;padding:var(--s-4) var(--s-4);border:1px solid var(--line);border-radius:var(--r-sm)}
.files .nm{font-weight:600;overflow-wrap:anywhere}.files select{font:inherit;font-size:var(--fs-body);padding:var(--s-2) var(--s-2);border:1px solid var(--line-2);border-radius:var(--r-sm)}
.files .st{grid-column:1/-1;font-size:var(--fs-sm);color:var(--muted)}.files .st.bad{color:var(--primary)}.files .st.ok{color:var(--success)}
.bar2{height:4px;border-radius:var(--r-xs);background:var(--line);overflow:hidden;grid-column:1/-1}.bar2 i{display:block;height:100%;width:0;background:var(--navy);transition:width .2s}
.done{text-align:center;padding:var(--s-8) 0}.done .big{font-size:var(--fs-display);font-weight:700;margin:var(--s-4) 0}
.nextd{list-style:none;margin:0 auto var(--s-6);padding:0;max-width:26em;display:grid;gap:var(--s-4);text-align:start;counter-reset:d}
.nextd li{counter-increment:d;display:grid;grid-template-columns:32px 1fr;column-gap:var(--s-4);align-items:start}
.nextd li::before{content:counter(d);grid-row:1/span 2;width:32px;height:32px;border-radius:50%;background:var(--navy);color:var(--on-dark);font-weight:600;display:grid;place-items:center}
.nextd b{font-size:var(--fs-body)}.nextd span{font-size:var(--fs-sm);color:var(--muted)}
.done .no{display:inline-block;font-size:var(--fs-title);font-weight:700;padding:var(--s-2) var(--s-4);border-radius:var(--r-sm);background:var(--surface-2);margin:var(--s-2) 0 var(--s-4)}
.hp{position:absolute;inset-inline-start:-9999px;width:1px;height:1px;overflow:hidden}
/* phone action bar (LIVE pages, phones only) */
.actbar{display:none}
@media (max-width:720px){.actbar{position:fixed;inset-inline:0;bottom:0;z-index:65;display:grid;grid-template-columns:1.4fr 1fr;gap:var(--s-2);padding:var(--s-2) var(--s-4) calc(var(--s-2) + env(safe-area-inset-bottom));background:var(--surface);border-top:1px solid var(--line);box-shadow:var(--sh-2);transition:transform .2s var(--ease)}
.actbar .btn{justify-content:center;padding:var(--s-2) var(--s-4);min-height:48px}
.actbar .btn.wa{border-color:var(--line-2);color:var(--text)}
.actbar.off{transform:translateY(110%)}
body.has-ab{padding-bottom:calc(64px + env(safe-area-inset-bottom))}
body.menu-open .actbar{transform:translateY(110%)}}
/* footer */
footer{background:var(--navy);color:var(--on-dark);padding:var(--s-20) 0 var(--s-6);font-size:var(--fs-body)}
.ft{display:grid;grid-template-columns:1.4fr .8fr .8fr 1fr;gap:var(--s-12)}
.ft-logo{height:76px;width:auto;margin-bottom:var(--s-6)}
.ft h2{font-size:var(--fs-body);font-weight:600;line-height:1.5;margin:0 0 var(--s-4);opacity:.9}.ft ul{list-style:none;margin:0;padding:0;display:grid;gap:var(--s-2)}
.ft a{text-decoration:none;opacity:.78}.ft ul a{display:inline-flex;align-items:center;min-height:44px}.ft ul{gap:0}.ft a:hover{opacity:1}
.reg{display:flex;align-items:center;gap:var(--s-4);text-decoration:none;margin-top:var(--s-4)}
.reg img{width:46px;height:auto;border-radius:var(--r-xs)}.reg dl{margin:0;display:flex;flex-wrap:wrap;gap:var(--s-1) var(--s-6)}
.reg dt{font-size:var(--fs-sm);opacity:.7}.reg dd{margin:0;font-size:var(--fs-body);font-weight:600}
.ft-bottom{border-top:1px solid var(--line-on-dark);margin-top:var(--s-14);padding-top:var(--s-4);display:flex;flex-wrap:wrap;justify-content:space-between;gap:var(--s-2);font-size:var(--fs-sm);opacity:.7}
@media (max-width:1040px){.ft{grid-template-columns:1fr 1fr;gap:var(--s-8)}}@media (max-width:620px){.ft{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
@media (max-width:620px){.wrap{padding:0 var(--s-6)}.paths h2{padding:var(--s-6) var(--s-6) var(--s-2)}.path{padding:var(--s-6)}body{font-size:var(--fs-body)}.btns .btn{width:100%;justify-content:center}.hero .wrap{padding-bottom:var(--s-12)}}
/* live site without photos yet (.np = no photo, set by page() when LIVE): the hero is a drawing sheet (a fine grid on navy), text-only splits and tiles */
.hero.np{min-height:min(78vh,720px);background-color:var(--navy);background-image:linear-gradient(var(--fill-on-dark) 1px,transparent 1px),linear-gradient(90deg,var(--fill-on-dark) 1px,transparent 1px);background-size:var(--s-12) var(--s-12);background-position:center bottom}
.hero.short.np{min-height:min(56vh,520px)}
.hero.np .wrap{padding-top:calc(84px + var(--s-12))}
.hero.np::after{background:linear-gradient(to top,var(--navy) 0%,var(--scrim-3) 100%)}
.split>:only-child{grid-column:1/-1;max-width:44em}
.tile.np{min-height:0;background:var(--navy);transition:background .2s}.tile.np:hover{background:var(--navy-2)}
.tile.np{display:flex}.tile.np .in{position:static;padding:var(--s-8);flex:1;display:flex;flex-direction:column;align-items:flex-start}.tile.np .more{margin-top:auto}.tile.np h3{font-size:var(--fs-title)}
.tile.np::after{display:none}
.lost{padding:calc(84px + var(--s-20)) 0 var(--s-20)}.lost h1{font-size:var(--fs-display);line-height:1.25;margin:0 0 var(--s-4)}.lost p{color:var(--muted);margin:0 0 var(--s-8)}
@media (max-width:900px){.tile.np .in{padding:var(--s-6)}}
.head p .work{display:block;color:var(--text);font-weight:600;margin-bottom:var(--s-2)}
.stages-more{margin-top:var(--s-10)}
.sheet{margin:0;background:var(--surface);border:1px solid var(--line-2);border-radius:var(--r-sm);box-shadow:var(--sh-1);padding:var(--s-8)}
.sheet .sh{display:flex;justify-content:space-between;align-items:center;gap:var(--s-4);padding-bottom:var(--s-4);margin-bottom:var(--s-6);border-bottom:2px solid var(--navy)}
.sheet .sh b{font-size:var(--fs-title)}
.sheet .stamp{flex:none;font-size:var(--fs-sm);font-weight:700;color:var(--primary);border:1.5px solid var(--primary);border-radius:var(--r-xs);padding:var(--s-1) var(--s-2);transform:rotate(-4deg)}
.sheet dl{display:grid;grid-template-columns:auto 1fr;gap:var(--s-4) var(--s-6);margin:0}
.sheet dt{color:var(--muted);font-size:var(--fs-sm);padding-top:2px}
.sheet dd{margin:0;font-weight:600;line-height:1.6}
.sheet dd.nx{color:var(--primary)}
.sheet figcaption{margin-top:var(--s-6);padding-top:var(--s-4);border-top:1px solid var(--line);color:var(--muted);font-size:var(--fs-sm)}
@media (max-width:620px){.sheet{padding:var(--s-6)}.sheet dl{grid-template-columns:1fr;gap:var(--s-1)}.sheet dd{margin-bottom:var(--s-2)}}
"""

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'

NAV = [("index.html", "الرئيسية"), ("services-structure.html", "العظم"), ("services-finishing.html", "التشطيبات"),
       ("projects.html", "مشاريعنا"), ("about.html", "عن المؤسسة"), ("join.html", "اعمل معنا")]
if LIVE:  # no projects page until real projects exist; the store joins the menu, as on price/ and store/
    NAV = [n for n in NAV if n[0] != "projects.html"] + [("/store/", "مواد")]

WA = "https://wa.me/966573763445"
# Phone bar: the two ways to start, always one thumb away on phones (hidden while the hero buttons are on screen).
ACTBAR = f'<div class="actbar" id="actbar"><a class="btn red" href="price.html">اطلب عرض سعر</a><a class="btn wa" href="{WA}" rel="noopener">واتساب</a></div>'

JS = r"""
(function(){var t=document.getElementById('top');if(!t.classList.contains('solid')){var f=function(){t.classList.toggle('scrolled',scrollY>40)};addEventListener('scroll',f,{passive:true});f()}
var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');function s(){n.classList.remove('open');b.setAttribute('aria-expanded','false');document.body.classList.remove('menu-open')}
b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');document.body.classList.toggle('menu-open',o)});document.addEventListener('click',function(e){if(n.classList.contains('open')&&!e.target.closest('#nav,.menu-btn')){e.preventDefault();e.stopPropagation();s()}},true);n.addEventListener('click',function(e){if(e.target.closest('a'))s()});addEventListener('keydown',function(e){if(e.key==='Escape')s()});
var ab=document.getElementById('actbar'),hb=document.querySelector('.hero .btns');if(ab){document.body.classList.add('has-ab');if(hb&&'IntersectionObserver' in window)new IntersectionObserver(function(e){ab.classList.toggle('off',e[0].isIntersecting)}).observe(hb)}
var fb=document.querySelectorAll('.filters button');fb.forEach(function(x){x.addEventListener('click',function(){fb.forEach(function(y){y.setAttribute('aria-pressed',y===x)});var k=x.dataset.k;document.querySelectorAll('[data-kind]').forEach(function(c){c.hidden=!(k==='all'||c.dataset.kind.indexOf(k)>=0)})})});
var a=document.getElementById('ask');if(a)a.addEventListener('submit',function(e){e.preventDefault();var v=function(n){var el=a.elements[n];return el?(el.value||'').trim():''};var L=['السلام عليكم، أرغب في عرض سعر.'];if(v('name'))L.push('الاسم: '+v('name'));var k=a.querySelector('input[name=kind]:checked');if(k)L.push('نوع العمل: '+k.value);if(v('loc'))L.push('الموقع: '+v('loc'));if(v('note'))L.push('ملاحظات: '+v('note'));L.push('سأرفق المخططات في المحادثة.');window.open('https://wa.me/966573763445?text='+encodeURIComponent(L.join('\n')),'_blank','noopener')});
})();
"""

def live(html):
    """Template links → live URLs; paths made absolute so a page works at any depth (404.html is served anywhere)."""
    html = re.sub(r'href="([a-z-]+\.html)"', lambda m: f'href="{URL.get(m.group(1), m.group(1))}"', html)
    return html.replace('"../assets/', '"/assets/').replace('"../cr-logo.png"', '"/cr-logo.png"').replace('"../vat-logo.png"', '"/vat-logo.png"')

def nav_html(current=None, wa=False):
    links = "".join(f'<a href="{h}"{" aria-current=page" if h == current else ""}>{t}</a>' for h, t in NAV)
    if wa: links += f'<a class="wa" href="{WA}" rel="noopener">واتساب المبيعات</a>'
    return links + '<a class="cta" href="price.html">اطلب عرض سعر</a>'

def page(fname, title, desc, body, hero=True, current=None, extra=""):
    navlinks = nav_html(current, wa=True)
    url = SITE + URL.get(fname, "/")
    meta = ('<meta name="robots" content="noindex, nofollow">' if not LIVE or fname == "404.html" else
            f'<link rel="canonical" href="{url}">\n<meta property="og:type" content="website">\n<meta property="og:locale" content="ar_SA">\n'
            f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{SITE}/assets/logo-navy.png">')
    if LIVE:  # no photos live yet: mark photo-less heroes and tiles (plain classes, so browsers without :has get them too)
        body = body.replace('class="hero short"', 'class="hero short np"').replace('class="hero"', 'class="hero np"').replace('class="tile rv"', 'class="tile np rv"')
        if fname == "index.html":  # Meta's domain verification (was on the old home) and the old privacy anchor
            meta += '\n<meta name="facebook-domain-verification" content="aycffcljudn747i5xb2561mej8nihe">'
            extra += "\nif(location.hash==='#privacy')location.replace('/privacy/');"
    preview = "" if LIVE else '<div class="preview">نسخة تجريبية للمراجعة — الصور والمشاريع تجريبية وتُستبدل بصور ومشاريع حقيقية قبل النشر.</div>\n'
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{meta}
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#1d2533">
<link rel="icon" href="../assets/mark.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body{'' if LIVE else ' class="has-preview"'}>
<a class="skip" href="#main">تخطَّ إلى المحتوى</a>
{preview}<header class="top{'' if hero else ' solid'}" id="top">
  <div class="wrap bar">
    <a class="logo" href="index.html" aria-label="مؤسسة طاء الرائدة — الرئيسية"><img class="lw" src="../assets/logo-white.png" alt="" width="73" height="50"><img class="ln" src="../assets/logo-navy.png" alt="مؤسسة طاء الرائدة" width="73" height="50"></a>
    <button class="menu-btn" type="button" aria-label="القائمة" aria-expanded="false" aria-controls="nav"><span></span></button>
    <nav class="nav" id="nav" aria-label="القائمة الرئيسية">{navlinks}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
{FOOTER}
{ACTBAR if LIVE else ""}
<script>{JS}{extra}</script>
</body>
</html>"""

FOOTER = """<footer>
  <div class="wrap">
    <div class="ft">
      <div>
        <img class="ft-logo" src="../assets/logo-white.png" alt="مؤسسة طاء الرائدة" width="111" height="76">
        <p style="margin:0;opacity:.78;max-width:30em">مقاول عام لأعمال العظم والتشطيبات للفلل والمباني السكنية في المنطقة الشرقية.</p>
        <a class="reg" href="https://qr.saudibusiness.gov.sa/viewcr?nCrNumber=KW+GlTMvFlPN5T3lu9RGoQ==" target="_blank" rel="noopener"><img src="../cr-logo.png" alt="السجل التجاري" width="46" height="47"><dl><div><dt>السجل التجاري</dt><dd class="ltr">2053120305</dd></div><div><dt>الرقم الوطني الموحد</dt><dd class="ltr">7027449532</dd></div></dl></a>
        <div class="reg"><img src="../vat-logo.png" alt="ضريبة القيمة المضافة" width="46" height="59"><dl><div><dt>الرقم الضريبي</dt><dd class="ltr">311156654900003</dd></div></dl></div>
      </div>
      <div><h2>الخدمات</h2><ul><li><a href="services-structure.html">أعمال العظم</a></li><li><a href="services-finishing.html">أعمال التشطيبات</a></li><li><a href="projects.html">مشاريعنا</a></li></ul></div>
      <div><h2>المؤسسة</h2><ul><li><a href="about.html">عن المؤسسة</a></li><li><a href="join.html">اعمل معنا</a></li><li><a href="price.html">اطلب عرض سعر</a></li><li><a href="contact.html">تواصل معنا</a></li><li><a href="privacy.html">الخصوصية</a></li><li><a href="/d/">دخول الموظفين</a></li></ul></div>
      <div><h2>تواصل معنا</h2><ul>
        <li><a href="tel:+966573763445">المبيعات: <span class="ltr">0573763445</span></a></li>
        <li><a href="https://wa.me/966534854554">مقاولو الباطن والمشتريات: <span class="ltr">0534854554</span></a></li>
        <li><a href="mailto:info@taaa.sa" class="ltr">info@taaa.sa</a></li>
        <li style="opacity:.78">3371 شارع إبراهيم الشاطبي، حي المنتزه، سيهات 32452</li></ul></div>
    </div>
    <div class="ft-bottom"><span>© 2026 مؤسسة طاء الرائدة للمقاولات العامة. جميع الحقوق محفوظة.</span><span class="ltr">Taa Alraidah For General Contracting Est. · CR 2053120305 · VAT 311156654900003</span></div>
  </div>
</footer>"""

if LIVE:
    FOOTER = FOOTER.replace('<li><a href="projects.html">مشاريعنا</a></li>', '<li><a href="/store/">مواد</a></li>')

# Real photos (owner, 3 Dec 2026: «بلا صور الآن»): a slot renders only when assets/photos/<key>.jpg exists. Put a photo there only
# with the customer's consent; until then the live site shows no picture and the review build keeps its demo one.
PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "photos")
def photo(key, demo, alt, cls=""):
    if os.path.exists(os.path.join(PHOTO_DIR, key + ".jpg")):
        return f'<figure class="shot {cls}" style="margin:0"><img src="/assets/photos/{key}.jpg" alt="{alt}" loading="{"eager" if key == "hero" else "lazy"}"></figure>'
    return ph(demo, alt, cls)
def ph(src, alt, cls=""):
    if LIVE: return ""  # demo pictures never go live; real photos replace this helper's demo set
    return f'<figure class="ph {cls}" data-demo style="margin:0"><img src="img/{src}" alt="{alt}" loading="lazy"></figure>'

PROJECTS = [
    ("p1.svg", "فيلا سكنية من دورين", "الظهران", "عظم", "منجز", "structure done"),
    ("p2.svg", "فيلا سكنية مع ملحق", "الخبر", "عظم", "جاري التنفيذ", "structure active"),
    ("p3.svg", "فيلا سكنية", "القطيف", "عظم وتشطيب", "منجز", "structure finishing done"),
    ("p4.svg", "تشطيب فيلا سكنية", "سيهات", "تشطيب", "منجز", "finishing done"),
    ("p5.svg", "فيلتان متجاورتان", "الظهران", "عظم", "منجز", "structure done"),
    ("p6.svg", "مبنى سكني", "الدمام", "عظم", "جاري التنفيذ", "structure active"),
]
def pcard(p, i):
    img, name, city, kind, status, k = p
    st = "chip red" if status == "جاري التنفيذ" else "chip"
    return f'<a class="pcard rv" href="project.html" data-kind="{k}">{ph(img, name)}<div class="meta"><span class="chip">{kind}</span><span class="{st}">{status}</span></div><h3>{name} — {city}</h3><p>مشروع تجريبي {i}: يُستبدل بمشروع حقيقي وصوره.</p></a>'

# ---------- home ----------
RAIL = """<ol class="rail rv">
      <li><span class="dot">1</span><div><b>تجهيز الأرض</b><span>الحفر والإحلال، وإسناد جوانب الحفر عند الحاجة.</span></div></li>
      <li class="gate"><span class="dot">2</span><div><b>القواعد والرقاب</b><span>اعتماد الحديد والشدة قبل الصب.</span><em>نقطة توقف</em></div></li>
      <li class="gate"><span class="dot">3</span><div><b>الميدات والدفان</b><span>صب الميدات، ثم الدفان حول الأساسات.</span><em>نقطة توقف</em></div></li>
      <li class="gate"><span class="dot">4</span><div><b>الأعمدة والأسقف</b><span>دوراً بعد دور، مع سباكة وكهرباء العظم.</span><em>نقطة توقف</em></div></li>
      <li><span class="dot">5</span><div><b>الطابوق</b><span>طابوق معزول للجدران الخارجية حسب الكود.</span></div></li>
      <li><span class="dot">6</span><div><b>السترة والسور والتسليم</b><span>سترة السطح والوارش والسور، ثم محضر التسليم.</span></div></li>
    </ol>"""
# What reaches the owner from the site each day, drawn as an example (not a real project's report).
SHEET = """<figure class="sheet rv" aria-label="نموذج توضيحي للتقرير اليومي">
        <div class="sh"><b>التقرير اليومي</b><span class="stamp">نموذج توضيحي</span></div>
        <dl>
          <dt>المرحلة</dt><dd>الأعمدة والأسقف · الدور الأول</dd>
          <dt>في الموقع</dt><dd>فريق النجارة وفريق الحديد</dd>
          <dt>أُنجز اليوم</dt><dd>تركيب شدة سقف الدور الأول</dd>
          <dt>المرفقات</dt><dd>صور الموقع ومقطع نهاية اليوم</dd>
          <dt>التالي</dt><dd class="nx">طلب اعتماد الاستشاري ومفتش التأمين للحديد والشدة، قبل الصب</dd>
        </dl>
        <figcaption>مثال يوضّح شكل التقرير، وليس من مشروع حقيقي.</figcaption>
      </figure>"""
# Project count from the bot's project register (owner approved, 3 Dec 2026). Update the figures and the date together.
ASSURE = '<p class="assure">السعر خلال 24 ساعة · الطلب مجاني وبلا التزام · يراجعه مهندس قبل أن يصلك</p>'
WORK = "37 مشروعاً منذ 2024، منها 18 أعمال عظم و19 تشطيبات (حتى ديسمبر 2026)."
PHONE = """<figure class="phone rv" aria-label="مثال توضيحي لطلب فحص في واتساب">
      <div class="dev"><div class="scr">
        <div class="hd"><i aria-hidden="true">ط</i><span>نظام المشروع<small>واتساب</small></span></div>
        <div class="chat">
          <p class="m"><b>قراءة 1 من 1: السباكة – التمديدات</b>ميل خطوط الصرف (%)<br><span class="lim">المسموح: لا يقل عن 1 %</span><br>اكتب القراءة المقاسة رقماً:<span class="bt">لم تُقس</span></p>
          <p class="m me">1.5</p>
          <p class="m"><b>قائمة تحقق مهندس الموقع</b>هل كل البنود مطابقة؟<span class="bt">مطابق ✅</span></p>
          <p class="m me">مطابق ✅</p>
          <p class="m me">📷 4 صور</p>
          <p class="m">تم ✅ أُرسل طلب الفحص للمراجع الفني، ثم الاستشاري. لا يُغطّى العمل قبل الإفراج.</p>
        </div>
      </div></div>
      <figcaption>مثال توضيحي لطلب فحص من الموقع، وليس من مشروع حقيقي.</figcaption>
    </figure>"""
HOME_PROJECTS = "" if LIVE else f"""<section class="grey">
  <div class="wrap">
    <div class="head c rv"><div><p class="eyebrow">مشاريعنا</p><h2 class="big">من مشاريعنا</h2></div><a class="btn ghost" href="projects.html">كل المشاريع</a></div>
    <div class="cards">{"".join(pcard(p,i+1) for i,p in enumerate(PROJECTS[:3]))}</div>
  </div>
</section>
"""
home = f"""
<section class="hero" style="padding:0" aria-labelledby="h1">
  {photo("hero","hero.svg","فيلا سكنية من تنفيذ المؤسسة")}
  <div class="wrap">
    <p class="crumb">مقاول عام · المنطقة الشرقية</p>
    <h1 id="h1">نبني بيتك كما رُسم، مرحلةً مرحلة.</h1>
    <p class="lede">أعمال العظم والتشطيبات للفلل والمباني السكنية، وفق المخططات المعتمدة وتحت رقابة الاستشاري.</p>
    <div class="btns"><a class="btn red" href="price.html">اطلب عرض سعر {ARROW}</a>{'<a class="btn line" href="https://wa.me/966573763445">واتساب المبيعات</a>' if LIVE else '<a class="btn line" href="projects.html">شاهد مشاريعنا</a>'}</div>
    {ASSURE}
  </div>
</section>
<div class="paths" aria-label="من أين تبدأ؟">
  <div class="wrap">
    <h2>من أين تبدأ؟</h2>
    <a class="path" href="services-structure.html"><b>أرض أريد بناءها {ARROW}</b><span>أعمال العظم كاملة، من تجهيز الأرض إلى سترة السطح والسور.</span></a>
    <a class="path" href="services-finishing.html"><b>مبنى عظم أريد تشطيبه {ARROW}</b><span>خمس باقات تشمل المواد، أو المصنعية فقط، أو بنود محددة.</span></a>
    <a class="path" href="join.html"><b>أنا مقاول باطن أو مورد {ARROW}</b><span>نعمل مع فرق وموردين ملتزمين بالمواعيد والجودة.</span></a>
  </div>
</div>

<section>
  <div class="wrap">
    <div class="split rv">
      {photo("about","structure.svg","هيكل خرساني أثناء التنفيذ")}
      <div>
        <p class="eyebrow">عن المؤسسة</p>
        <h2>نُسعِّر من المخططات المعتمدة، وننفّذ ما فيها كما هو.</h2>
        <p>ويصلك من الموقع كل يوم تقرير: من حضر، وما أُنجز، وصور نهاية اليوم، وما ينتظر الاعتماد قبل الخطوة التالية.</p>
        <a class="more" href="about.html">تعرّف علينا {ARROW}</a>
      </div>
      {SHEET if LIVE else ""}
    </div>
  </div>
</section>

<section class="grey">
  <div class="wrap">
    <div class="head rv"><div><h2 class="big">مرحلةً مرحلة، ولا خرسانة قبل الاعتماد.</h2></div><p><b class="work">{WORK}</b> النقاط الحمراء نقاط توقف: لا ننتقل إلى المرحلة التالية قبل اعتمادها.</p></div>
    {RAIL}
    <a class="more stages-more" href="services-structure.html">تفاصيل كل مرحلة {ARROW}</a>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head c rv"><div><p class="eyebrow">خدماتنا</p><h2 class="big">العظم والتشطيبات، تحت إدارة واحدة.</h2></div></div>
    <div class="tiles">
      <a class="tile rv" href="services-structure.html">{photo("structure","rebar.svg","حديد سقف قبل الصب")}<div class="in"><h3>أعمال العظم</h3><p>ثلاث باقات، من التنفيذ والإدارة إلى تجهيز الأرض والتوريد كاملاً.</p><span class="more">تفاصيل الباقات {ARROW}</span></div></a>
      <a class="tile rv" href="services-finishing.html">{photo("finishing","finishing.svg","تشطيب داخلي")}<div class="in"><h3>أعمال التشطيبات</h3><p>خمس باقات بالمواد، أو المصنعية فقط، أو بنود محددة.</p><span class="more">باقات التشطيب {ARROW}</span></div></a>
    </div>
  </div>
</section>

{HOME_PROJECTS}
<section class="grey">
  <div class="wrap">
    <div class="head rv"><div><p class="eyebrow">الجودة</p><h2 class="big">كيف نتحقق من الجودة.</h2></div><p>خطوات مسجّلة في نظام المشروع لكل مرحلة، بالصور، وبمن اعتمدها ومتى.</p></div>
    <div class="qa-wrap">
    <ol class="qa rv">
      <li><small>قبل البدء</small><h3>إذن بدء العمل</h3><p>لا يبدأ أي بند قبل التأكد من المخطط المعتمد وآخر نسخة منه، وتوفّر المواد، وجاهزية الموقع والسلامة.</p></li>
      <li><small>قبل التغطية</small><h3>الفحص والاعتماد</h3><p>يفحص مهندس الموقع العمل ويصوّره قبل أن يُغطّى، ثم تعتمده الجهات المطلوبة في خطة الفحص، كالاستشاري ومفتش التأمين.</p></li>
      <li><small>عند الملاحظة</small><h3>لكل ملاحظة مسؤول وموعد</h3><p>تُسجَّل كل ملاحظة باسم المسؤول عنها وموعد إصلاحها، ولا تُغلق إلا بصور الإصلاح بعد مراجعتها.</p></li>
      <li><small>عند التسليم</small><h3>الاستلام بالاختبار</h3><p>اختبارات قبل الاستلام، مثل مقاومة العزل في الكهرباء، وضغط خطوط التغذية في السباكة، والغمر بالماء 48 ساعة للعزل.</p></li>
    </ol>
    {PHONE}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head rv"><div><p class="eyebrow">التزاماتنا</p><h2 class="big">قواعد لا نتنازل عنها.</h2></div><p>ثابتة في كل مشروع، مهما كانت الباقة أو السعر.</p></div>
    <div class="commit c3 rv">
      <div><h3>الكميات</h3><p>حصر كميات للمالك قبل كل مرحلة.</p></div>
      <div><h3>الموقع</h3><p>السور المؤقت ولوحة المشروع قبل بدء الحفر، وإسناد جوانب الحفر عند الحاجة.</p></div>
      <div><h3>الضمان</h3><p>10 سنوات على الهيكل الإنشائي، ومعالجة ملاحظات الضمان خلال أسبوع.</p></div>
    </div>
  </div>
</section>

<section class="grey">
  <div class="wrap">
    <div class="head c rv"><div><h2 class="big">قبل أن تطلب</h2></div></div>
    <div class="faq rv">
      <details><summary>أبدأ بلا مخططات؟</summary><p>ابدأ طلبك الآن، وما ليس عندك من المخططات أرسله لاحقاً على واتساب، ونكمل التسعير. السعر النهائي مبني على المخططات المعتمدة.</p></details>
      <details><summary>على أي أساس يُحسب السعر؟</summary><p>على المخططات الإنشائية والمعمارية المعتمدة لمشروعك. السعر إجمالي، ويحدد عرض السعر ما يشمله وما لا يشمله.</p></details>
      <details><summary>متى تُستحق الدفعات؟</summary><p>كل دفعة مرتبطة بمرحلة منجزة ومحددة في العقد.</p></details>
      <details><summary>ماذا عن الأعمال الإضافية؟</summary><p>أي عمل خارج العقد يُسعَّر ويعتمده المالك كتابياً قبل تنفيذه.</p></details>
    </div>
  </div>
</section>

<div class="band"><div class="wrap"><div><h2>عندك مخططات جاهزة؟ أرسلها ونعطيك سعراً مبنياً عليها.</h2>{ASSURE}</div><div class="btns"><a class="btn" href="price.html">اطلب عرض سعر {ARROW}</a><a class="btn wa" href="https://wa.me/966573763445" rel="noopener">واتساب</a></div></div></div>
"""

# ---------- structure ----------
structure = f"""
<section class="hero short" style="padding:0">
  {photo("about","structure.svg","هيكل خرساني أثناء التنفيذ")}
  <div class="wrap">
    <p class="crumb"><a href="index.html">الرئيسية</a> / خدماتنا</p>
    <h1>أعمال العظم</h1>
    <p class="lede">من الحفر إلى سترة السطح والسور، شاملةً سباكة وكهرباء العظم والطابوق المعزول للجدران الخارجية.</p>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head rv"><div><p class="eyebrow">الباقات</p><h2 class="big">ثلاث باقات، والجودة واحدة.</h2></div><p>تختار الباقة حسب ما تريد أن تتولاه بنفسك. الضمان والمواصفات والرقابة واحدة في الباقات الثلاث.</p></div>
    <div class="pkgs">
      <article class="pkg rv"><small>الباقة الأولى</small><h3>التنفيذ والإدارة</h3><p>يورّد المالك المواد، وينفّذ المقاول ويدير الموقع.</p><ul class="ticks"><li>حصر كميات للمالك قبل كل مرحلة</li><li>سباكة وكهرباء العظم</li><li>المسامير والشنبر والفواصل وسلك الربط</li><li>كاميرا للموقع</li></ul></article>
      <article class="pkg hl rv"><small>الباقة الثانية</small><h3>التنفيذ والتوريد والإدارة</h3><p>يورّد المقاول المواد وينفّذ ويدير الموقع.</p><ul class="ticks"><li>كل ما في الباقة الأولى</li><li>توريد المواد</li><li>إسناد جوانب الحفر</li><li>ماء الموقع وكهرباؤه والحراسة</li></ul></article>
      <article class="pkg rv"><small>الباقة الثالثة</small><h3>تجهيز الأرض والتنفيذ والتوريد والإدارة</h3><p>الباقة الثانية مضافاً إليها تجهيز الأرض.</p><ul class="ticks"><li>كل ما في الباقة الثانية</li><li>الحفر</li><li>الإحلال والدفان</li></ul></article>
    </div>
    <p class="rv" style="margin:var(--s-8) 0 0;color:var(--muted)">في كل الباقات: السور المؤقت ولوحة المشروع من أول يوم، والطابوق المعزول، والسور الدائم، والوارش.</p>
  </div>
</section>
<section class="grey">
  <div class="wrap">
    <div class="head rv"><div><p class="eyebrow">مراحل العظم</p><h2 class="big">من الأرض إلى السطح.</h2></div><p>النقاط الحمراء نقاط توقف: لا ننتقل إلى المرحلة التالية قبل اعتمادها.</p></div>
    {RAIL}
  </div>
</section>
<section>
  <div class="wrap">
    <div class="split rv">{photo("structure","rebar.svg","حديد سقف قبل الصب")}<div><p class="eyebrow">قبل كل صبّة</p><h2>لا خرسانة قبل الاعتماد.</h2><p>يُقص الحديد ويُركَّب حسب المخططات التنفيذية المعتمدة، ثم يعتمد الاستشاري ومفتش التأمين الحديد والشدة. بعدها فقط تُحدَّد الصبّة، وتُعالَج الخرسانة بعدها حسب كود البناء السعودي.</p></div></div>
  </div>
</section>
<section class="grey">
  <div class="wrap">
    <div class="head c rv"><div><p class="eyebrow">أسئلة متكررة</p><h2 class="big">قبل أن تسأل</h2></div></div>
    <div class="faq rv">
      <details><summary>على أي أساس يُحسب السعر؟</summary><p>على المخططات الإنشائية والمعمارية المعتمدة لمشروعك. السعر إجمالي، ويحدد عرض السعر ما يشمله وما لا يشمله.</p></details>
      <details><summary>متى تُستحق الدفعات؟</summary><p>كل دفعة مرتبطة بمرحلة منجزة ومحددة في العقد.</p></details>
      <details><summary>ماذا عن الأعمال الإضافية؟</summary><p>أي عمل خارج العقد يُسعَّر ويعتمده المالك كتابياً قبل تنفيذه.</p></details>
      <details><summary>ما غير المشمول في السعر؟</summary><p>الرسوم الحكومية، ورسوم شركتي الماء والكهرباء، والعزل المائي بالممبرين وما فوقه من حماية.</p></details>
      <details><summary>كم مدة الضمان؟</summary><p>10 سنوات على الهيكل الإنشائي حسب كود البناء السعودي، في كل الباقات.</p></details>
    </div>
  </div>
</section>
<div class="band"><div class="wrap"><h2>أرسل مخططاتك ونعطيك سعراً للباقات الثلاث.</h2><div class="btns"><a class="btn" href="price.html">اطلب عرض سعر {ARROW}</a><a class="btn wa" href="https://wa.me/966573763445" rel="noopener">واتساب</a></div></div></div>
"""

# ---------- finishing ----------
trades = [("الكهرباء","التأسيس والتشطيب، والنقاط حسب المخطط.","بالنقطة"),("السباكة","تغذية وصرف، والنقطة هي كل مخرج تغذية أو صرف.","بالنقطة"),
          ("اللياسة","طرطشة وبؤج ولياسة للجدران والأسقف.","بالمتر المربع"),("البلاط الداخلي","أرضيات وجدران دورات المياه والمطابخ.","بالمتر المربع"),
          ("البلاط الخارجي","الأحواش والممرات والواجهات.","بالمتر المربع"),("الدهانات","داخلية وخارجية.","بالمتر المربع"),
          ("أسقف الجبس","أسقف معلّقة وتصاميم حسب المخطط.","بالمتر المربع"),("العزل","حسب البنود المحددة في عرض السعر.","بالمتر المربع")]
finishing = f"""
<section class="hero short" style="padding:0">
  {photo("finishing","finishing.svg","تشطيب داخلي")}
  <div class="wrap">
    <p class="crumb"><a href="index.html">الرئيسية</a> / خدماتنا</p>
    <h1>أعمال التشطيبات</h1>
    <p class="lede">خمس باقات تشمل المواد والتنفيذ والإدارة، أو التشطيب الكامل بالمصنعية فقط، أو بنود محددة تختارها.</p>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head rv"><div><p class="eyebrow">الباقات</p><h2 class="big">خمس باقات، كل واحدة تزيد على التي قبلها.</h2></div><p>الباقات الخمس تشمل المواد والتنفيذ والإدارة. كل باقة تشمل ما في التي قبلها وتضيف عليها.</p></div>
    <div class="pkgs five">
      <article class="pkg rv"><h3>الباقة الأساسية</h3><ul class="ticks"><li>الكهرباء والسباكة بالمواد</li><li>اللياسة والدهان والجبس بالمواد</li><li>العزل بالمواد</li><li>تركيب البلاط مع مواد التسوية</li></ul><p class="ex">غير مشمول: البلاط واللاصق والترويب (يوفرها المالك).</p></article>
      <article class="pkg rv"><h3>الباقة المتقدمة</h3><p>كل ما في الأساسية، وتضيف:</p><ul class="ticks"><li>مواد البلاط الداخلي والدرج</li><li>الأبواب الداخلية</li><li>النوافذ</li><li>ماء الموقع وكهرباؤه</li></ul></article>
      <article class="pkg rv"><h3>الباقة المتميزة</h3><p>كل ما في المتقدمة، وتضيف:</p><ul class="ticks"><li>مواد البلاط الخارجي</li><li>الأبواب الخارجية والبوابات</li></ul></article>
      <article class="pkg rv"><h3>الباقة الفاخرة</h3><p>كل ما في المتميزة، وتضيف:</p><ul class="ticks"><li>المطابخ</li><li>أنظمة التيار الخفيف</li><li>التجهيزات الداخلية</li><li>الأعمال الخارجية</li></ul></article>
      <article class="pkg rv"><h3>الباقة الشاملة</h3><p>كل ما في الفاخرة، وتضيف:</p><ul class="ticks"><li>المصعد</li><li>أعمال الديكور</li><li>المسبح إن وُجد في المخططات</li></ul></article>
    </div>
    <p class="rv" style="margin:var(--s-8) 0 0;color:var(--muted)">التكييف غير مشمول في الباقات، ويُضاف عند الطلب. ستصلك تفاصيل الباقة ومواصفات موادها مع عرض السعر.</p>
  </div>
</section>
<section class="grey">
  <div class="wrap">
    <div class="split rev rv">{ph("tiles.svg","بلاط داخلي")}<div><p class="eyebrow">بدون مواد</p><h2>التشطيب الكامل بالمصنعية فقط.</h2><p>إن أردت توريد المواد بنفسك: ننفّذ وندير الموقع، والمواد من المالك. المصنعية بالمتر المربع أو بالنقطة.</p><a class="more" href="price.html">اطلب عرض سعر {ARROW}</a></div></div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head rv"><div><p class="eyebrow">بنود محددة</p><h2 class="big">أو تختار البنود التي تحتاجها.</h2></div><p>بند واحد أو أكثر، مع المواد أو بدونها. طريقة عدّ النقاط مشروحة في عرض السعر، فتعرف بالضبط ما تدفع مقابله.</p></div>
    <div class="trades">{"".join(f'<div class="trade rv"><h3>{a}</h3><p>{b}</p><span class="unit">{c}</span></div>' for a,b,c in trades)}</div>
  </div>
</section>
<section class="grey">
  <div class="wrap">
    <div class="head c rv"><div><p class="eyebrow">أسئلة متكررة</p><h2 class="big">قبل أن تسأل</h2></div></div>
    <div class="faq rv">
      <details><summary>هل يلزم أن آخذ باقة كاملة؟</summary><p>لا. تختار باقة، أو التشطيب الكامل بالمصنعية فقط، أو بنوداً محددة يُسعَّر كل بند منها وحده.</p></details>
      <details><summary>هل التكييف مشمول؟</summary><p>التكييف غير مشمول في الباقات، ويُضاف عند الطلب.</p></details>
      <details><summary>كيف تُعدّ نقاط الكهرباء والسباكة؟</summary><p>نقطة السباكة هي كل مخرج تغذية أو صرف، ونقاط الكهرباء حسب المخطط. التفاصيل مكتوبة في عرض السعر.</p></details>
      <details><summary>ماذا عن الأعمال الإضافية؟</summary><p>أي عمل خارج العقد يُسعَّر ويعتمده المالك كتابياً قبل تنفيذه.</p></details>
    </div>
  </div>
</section>
<div class="band"><div class="wrap"><h2>اختر باقتك أو بنودك، ونرسل لك السعر.</h2><div class="btns"><a class="btn" href="price.html">اطلب عرض سعر {ARROW}</a><a class="btn wa" href="https://wa.me/966573763445" rel="noopener">واتساب</a></div></div></div>
"""

# ---------- projects ----------
projects = f"""
<section class="hero short" style="padding:0">
  {ph("p3.svg","فيلا سكنية من مشاريع المؤسسة")}
  <div class="wrap"><p class="crumb"><a href="index.html">الرئيسية</a> / مشاريعنا</p><h1>مشاريعنا</h1><p class="lede">فلل ومبانٍ سكنية في المنطقة الشرقية، عظماً وتشطيباً.</p></div>
</section>
<section>
  <div class="wrap">
    <div class="filters" role="group" aria-label="تصفية المشاريع">
      <button data-k="all" aria-pressed="true">الكل</button><button data-k="structure" aria-pressed="false">عظم</button><button data-k="finishing" aria-pressed="false">تشطيب</button><button data-k="active" aria-pressed="false">جاري التنفيذ</button><button data-k="done" aria-pressed="false">منجز</button>
    </div>
    <div class="cards">{"".join(pcard(p,i+1) for i,p in enumerate(PROJECTS))}</div>
  </div>
</section>
<div class="band"><div class="wrap"><h2>مشروعك القادم يبدأ بالمخططات.</h2><div class="btns"><a class="btn" href="price.html">اطلب عرض سعر {ARROW}</a><a class="btn wa" href="https://wa.me/966573763445" rel="noopener">واتساب</a></div></div></div>
"""

# ---------- one project (template) ----------
project = f"""
<section class="hero short" style="padding:0">
  {ph("p1.svg","فيلا سكنية من دورين — الظهران")}
  <div class="wrap"><p class="crumb"><a href="index.html">الرئيسية</a> / <a href="projects.html">مشاريعنا</a></p><h1>فيلا سكنية من دورين — الظهران</h1><p class="lede">مشروع تجريبي يوضّح شكل صفحة المشروع، ويُستبدل بمشروع حقيقي.</p></div>
</section>
<section>
  <div class="wrap">
    <div class="pfacts rv"><div><small>نوع العمل</small><b>عظم</b></div><div><small>الموقع</small><b>الظهران</b></div><div><small>مساحة البناء</small><b>— م²</b></div><div><small>مدة التنفيذ</small><b>— شهراً</b></div><div><small>الحالة</small><b>منجز</b></div></div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="split rv"><div class="prose"><p class="eyebrow">عن المشروع</p><h2 style="font-size:var(--fs-title);margin:0 0 var(--s-4)">ما نفّذناه</h2><p>هنا وصف قصير للمشروع: عدد الأدوار، والباقة المنفّذة، وما يميّزه. يُكتب من بيانات المشروع الحقيقية بعد موافقة صاحبه على النشر.</p><ul class="ticks"><li>تجهيز الأرض والحفر والإحلال</li><li>القواعد والميدات والأعمدة والأسقف</li><li>الطابوق المعزول والسور والسترة</li></ul></div>{ph("p2.svg","مرحلة الهيكل")}</div>
  </div>
</section>
<section class="grey">
  <div class="wrap">
    <div class="head c rv"><div><p class="eyebrow">صور المشروع</p><h2 class="big">من الموقع</h2></div></div>
    <div class="gallery rv">{ph("p1.svg","الواجهة")}{ph("rebar.svg","حديد السقف")}{ph("p2.svg","الهيكل")}{ph("structure.svg","الأعمدة")}{ph("tiles.svg","التشطيب")}</div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head c rv"><div><p class="eyebrow">المراحل</p><h2 class="big">كيف سار المشروع</h2></div></div>
    <ol class="rail rv">
      <li><span class="dot">1</span><div><b>تجهيز الأرض</b><span>تاريخ البدء</span></div></li>
      <li class="gate"><span class="dot">2</span><div><b>القواعد</b><span>تاريخ الصب</span></div></li>
      <li class="gate"><span class="dot">3</span><div><b>الميدات</b><span>تاريخ الصب</span></div></li>
      <li class="gate"><span class="dot">4</span><div><b>السقف الأول</b><span>تاريخ الصب</span></div></li>
      <li class="gate"><span class="dot">5</span><div><b>السقف الثاني</b><span>تاريخ الصب</span></div></li>
      <li><span class="dot">6</span><div><b>التسليم</b><span>تاريخ التسليم</span></div></li>
    </ol>
  </div>
</section>
<div class="band"><div class="wrap"><h2>تريد بيتاً مثله؟</h2><div class="btns"><a class="btn" href="price.html">اطلب عرض سعر {ARROW}</a><a class="btn wa" href="https://wa.me/966573763445" rel="noopener">واتساب</a></div></div></div>
"""

# ---------- about ----------
about = f"""
<section class="hero short" style="padding:0">
  {ph("team.svg","فريق المؤسسة في الموقع")}
  <div class="wrap"><p class="crumb"><a href="index.html">الرئيسية</a> / عن المؤسسة</p><h1>عن المؤسسة</h1><p class="lede">مقاول عام لأعمال العظم والتشطيبات للفلل والمباني السكنية، مقرّه سيهات ومشاريعه في المنطقة الشرقية.</p></div>
</section>
<section>
  <div class="wrap">
    <div class="split rv"><div class="prose"><p class="eyebrow">قصتنا</p><h2 style="font-size:var(--fs-title);margin:0 0 var(--s-4)">تأسست المؤسسة عام 2022.</h2>{"" if LIVE else "<p>هنا فقرة قصيرة عن بداية المؤسسة وما تريد أن تكون عليه، يكتبها المالك أو نكتبها معه. تبقى قصيرة وحقيقية، بلا شعارات عامة.</p>"}<p>نعمل بفرقنا وبمقاولي باطن نختارهم، ويتابع كل مشروع مهندس موقع ومهندس مشرف.</p></div>{ph("structure.svg","مشروع أثناء التنفيذ")}</div>
  </div>
</section>
<section class="dark">
  <div class="wrap">
    <div class="head rv"><div><p class="eyebrow" style="color:var(--on-dark)">كيف نعمل</p><h2 class="big">قواعد ثابتة في كل مشروع.</h2></div></div>
    <div class="commit rv">
      <div><h3>المخططات أولاً</h3><p>السعر مبني على التصميم الإنشائي والمعماري المعتمد، والتنفيذ يلتزم به.</p></div>
      <div><h3>الاعتماد قبل الصب</h3><p>الاستشاري ومفتش التأمين يعتمدان الحديد والشدة قبل كل صبّة.</p></div>
      <div><h3>الدفعات بالإنجاز</h3><p>كل دفعة مرتبطة بمرحلة منجزة ومحددة في العقد.</p></div>
      <div><h3>الضمان حسب الكود</h3><p>10 سنوات على الهيكل الإنشائي في كل الباقات.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head rv"><div><p class="eyebrow">السجلات الرسمية</p><h2 class="big">مؤسسة مسجّلة ومعروفة.</h2></div><p>يمكنك التحقق من السجل التجاري مباشرة من المركز السعودي للأعمال.</p></div>
    <div class="pfacts rv" style="grid-template-columns:repeat(3,1fr)"><div><small>السجل التجاري</small><b class="ltr">2053120305</b></div><div><small>الرقم الوطني الموحد</small><b class="ltr">7027449532</b></div><div><small>الرقم الضريبي</small><b class="ltr">311156654900003</b></div></div>
    <p style="margin-top:var(--s-6)"><a class="more" href="https://qr.saudibusiness.gov.sa/viewcr?nCrNumber=KW+GlTMvFlPN5T3lu9RGoQ==" target="_blank" rel="noopener">التحقق من السجل {ARROW}</a></p>
  </div>
</section>
"""

# ---------- join ----------
join = f"""
<div class="phead"><div class="wrap"><p class="crumb"><a href="index.html">الرئيسية</a> / اعمل معنا</p><h1>اعمل معنا</h1><p>مقاولو باطن، وموردون، وموظفون. نعمل مع من يلتزم بالمواعيد والجودة.</p></div></div>
<section>
  <div class="wrap">
    <div class="split rv">{ph("rebar.svg","فريق تركيب الحديد")}<div><p class="eyebrow">مقاولو الباطن</p><h2>حدادة ونجارة، طابوق ولياسة، بلاط ودهان، جبس وعزل، سباكة وكهرباء.</h2><p>نصرف مستحقات المقاول على ما أنجزه واعتمده مهندس الموقع والمهندس المشرف. أرسل لنا تخصصك والمنطقة التي تعمل فيها.</p><a class="btn navy" href="https://wa.me/966534854554?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%D8%8C%20%D8%A3%D9%86%D8%A7%20%D9%85%D9%82%D8%A7%D9%88%D9%84%20%D8%A8%D8%A7%D8%B7%D9%86%20%D9%88%D8%A3%D8%B1%D8%BA%D8%A8%20%D9%81%D9%8A%20%D8%A7%D9%84%D8%B9%D9%85%D9%84%20%D9%85%D8%B9%D9%83%D9%85" rel="noopener">تواصل مع المتابعة</a></div></div>
  </div>
</section>
<section class="grey">
  <div class="wrap">
    <div class="split rev rv">{ph("tiles.svg","مواد البناء")}<div><p class="eyebrow">الموردون</p><h2>حديد، خرسانة، طابوق، ومواد سباكة وكهرباء وتشطيب.</h2><p>أرسل لنا قائمة أسعارك والمناطق التي توصل إليها.</p><a class="btn navy" href="https://wa.me/966534854554?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%D8%8C%20%D8%A3%D9%86%D8%A7%20%D9%85%D9%88%D8%B1%D8%AF%20%D9%88%D8%A3%D8%B1%D8%BA%D8%A8%20%D9%81%D9%8A%20%D8%A7%D9%84%D8%AA%D8%B9%D8%A7%D9%85%D9%84%20%D9%85%D8%B9%D9%83%D9%85" rel="noopener">تواصل مع المشتريات</a></div></div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="split rv">{ph("team.svg","فريق المؤسسة")}<div><p class="eyebrow">الوظائف</p><h2>مهندسو مواقع، ومشرفون، وفنيون.</h2><p>أرسل سيرتك الذاتية والتخصص الذي تتقدّم له إلى البريد الإلكتروني.</p><a class="btn navy" href="mailto:info@taaa.sa?subject=%D8%B7%D9%84%D8%A8%20%D9%88%D8%B8%D9%8A%D9%81%D8%A9">أرسل سيرتك الذاتية</a></div></div>
  </div>
</section>
"""

# ---------- privacy (the old home's notice, word for word; Meta's WhatsApp policy link may point here) ----------
privacy = f"""
<div class="phead"><div class="wrap"><p class="crumb"><a href="index.html">الرئيسية</a> / الخصوصية</p><h1>الخصوصية والتواصل عبر واتساب</h1><p>المبيعات <a href="tel:+966573763445" class="ltr">0573763445</a> · <a href="mailto:info@taaa.sa" class="ltr">info@taaa.sa</a></p></div></div>
<section>
  <div class="wrap prose" style="max-width:48em">
    <p>تستخدم المؤسسة واتساب للتواصل مع عملائها وفريق العمل بخصوص مشاريعهم: تحديثات الأعمال، والاستلام، والدفعات، والملاحظات. تُستخدم البيانات المرسلة (الاسم، رقم الجوال، صور الأعمال) لتنفيذ المشروع ومتابعته فقط، ولا تُباع ولا تُشارك لأغراض تسويقية. يمكن لأي شخص طلب إيقاف الرسائل في أي وقت بالرد على الرسالة أو التواصل مع الرقم أعلاه.</p>
    <p lang="en" dir="ltr" style="text-align:left">We use WhatsApp to communicate with our clients and team about their projects (work updates, handovers, payments and notes). Data shared with us (name, mobile number, site photos) is used only to deliver and follow up the project and is never sold or shared for marketing. Anyone can ask to stop messages at any time by replying or contacting the number above.</p>
  </div>
</section>
"""

# ---------- contact ----------
contact = f"""
<div class="phead"><div class="wrap"><p class="crumb"><a href="index.html">الرئيسية</a> / تواصل معنا</p><h1>تواصل معنا</h1><p>للاستفسارات العامة. لطلب عرض سعر استخدم <a href="price.html">صفحة طلب التسعير</a>.</p></div></div>
<section>
  <div class="wrap">
    <div class="contact-grid">
      <form class="ask rv" id="ask" novalidate>
        <h2 style="font-size:var(--fs-title);margin:0">بيانات المشروع</h2>
        <p class="fine" style="font-size:var(--fs-body);margin-top:calc(-1 * var(--s-2))">لا يحفظ الموقع أي بيانات. ترسل الرسالة بنفسك عبر واتساب.</p>
        <div class="field"><label for="q-name">الاسم</label><input id="q-name" name="name" autocomplete="name"></div>
        <fieldset class="field"><legend>نوع العمل</legend><div class="seg"><label><input type="radio" name="kind" value="عظم" checked><span>عظم</span></label><label><input type="radio" name="kind" value="تشطيب"><span>تشطيب</span></label><label><input type="radio" name="kind" value="عظم وتشطيب"><span>عظم وتشطيب</span></label></div></fieldset>
        <div class="field"><label for="q-loc">موقع الأرض</label><input id="q-loc" name="loc" placeholder="الحي والمدينة"></div>
        <div class="field"><label for="q-note">ملاحظات</label><textarea id="q-note" name="note" placeholder="عدد الأدوار، المساحة، أي تفاصيل تفيدنا"></textarea></div>
        <button class="btn red" type="submit" style="justify-content:center">فتح رسالة واتساب للمبيعات</button>
        <p class="fine">عند الضغط تُفتح محادثة واتساب مع المبيعات (0573763445) ونص رسالتك جاهز.</p>
      </form>
      <div class="info rv">
        <a href="tel:+966573763445"><span class="ic"><svg viewBox="0 0 24 24"><rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/></svg></span><span><small>المبيعات</small><b class="ltr">057 376 3445</b></span></a>
        <a href="https://wa.me/966573763445"><span class="ic"><svg viewBox="0 0 24 24"><path d="M3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 8 19.4z"/></svg></span><span><small>واتساب المبيعات</small><b class="ltr">wa.me/966573763445</b></span></a>
        <a href="mailto:info@taaa.sa"><span class="ic"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6l8.5 7 8.5-7"/></svg></span><span><small>البريد الإلكتروني</small><b class="ltr">info@taaa.sa</b></span></a>
        <div><span class="ic"><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></span><span><small>العنوان الوطني</small><b>3371 شارع إبراهيم الشاطبي، حي المنتزه، سيهات 32452</b></span></div>
        {"" if LIVE else '<div class="map ph" data-demo style="display:block;padding:0;grid-template-columns:none"><img src="img/tiles.svg" alt="مكان الخريطة"></div>'}
      </div>
    </div>
  </div>
</section>
"""

price = f"""
<div class="phead"><div class="wrap"><p class="crumb"><a href="index.html">الرئيسية</a> / اطلب عرض سعر</p><h1>اطلب عرض سعر</h1><p>أجب عن أسئلة قصيرة، ثم ارفع مخططاتك. نسعّر مشروعك من مخططاته، ويراجع السعر مهندس قبل أن يصلك.</p><ul class="trust"><li>السعر خلال 24 ساعة</li><li id="tw">ضمان 10 سنوات</li><li>الطلب مجاني وبلا التزام</li></ul></div></div>
<section style="padding-top:var(--s-14)">
  <div class="wrap tool">
    <ol class="steps" aria-hidden="true"><li class="on"><span>طلبك ✓</span></li><li><span>اختيارك</span></li><li><span>بياناتك</span></li><li><span>المخططات</span></li></ol><p class="stepx" id="stepx" aria-live="polite"></p>

    <div class="q" id="s-use">
      <div class="opts" role="group" aria-label="نوع المشروع">
        <button class="opt" data-use="home"><b>بيت للسكن</b><span>فيلا أو دور أو بيت لعائلتك.</span>{ARROW}</button>
        <button class="opt" data-use="commercial"><b>مشروع تجاري</b><span>عمارة أو محلات أو مكاتب.</span>{ARROW}</button>
      </div>
    </div>

    <div class="q" id="s-have" hidden>
      <div class="opts" role="group" aria-label="نوع العمل">
        <button class="opt" data-go="land"><b>بناء الهيكل الخرساني (العظم)</b><span>من تجهيز الأرض إلى سترة السطح والسور.</span>{ARROW}</button>
        <button class="opt" data-go="finq"><b>أعمال التشطيبات</b><span>كهرباء وسباكة ولياسة وبلاط ودهان وجبس وعزل.</span>{ARROW}</button>
      </div>
    </div>

    <div class="q" id="s-strpk" hidden>
      <h2>أخبرنا عن مشروعك</h2><p>اختر الأقرب لمشروعك، ونقترح عليك الباقة التي تناسبه وتناسب ميزانيتك. ويبقى لك الاختيار.</p>
      <div class="fit">
        <fieldset class="chipq"><legend>موقع المشروع</legend><label><input type="radio" name="pcity" value="الخبر"><span>الخبر</span></label><label><input type="radio" name="pcity" value="الدمام"><span>الدمام</span></label><label><input type="radio" name="pcity" value="الظهران"><span>الظهران</span></label><label><input type="radio" name="pcity" value="القطيف"><span>القطيف</span></label><label><input type="radio" name="pcity" value="سيهات"><span>سيهات</span></label><label><input type="radio" name="pcity" value="صفوى"><span>صفوى</span></label><label><input type="radio" name="pcity" value="تاروت"><span>تاروت</span></label><label><input type="radio" name="pcity" value=""><span>مدينة أخرى</span></label></fieldset>
        <p class="ferr" id="e-pcity"></p>
        <div class="field"><label for="w-phood">الحي</label><input id="w-phood" name="phood" autocomplete="address-level3" placeholder="مثال: الشراع" aria-describedby="e-phood"><p class="ferr" id="e-phood"></p></div>
        <fieldset class="chipq"><legend>مواد البناء</legend>
          <label><input type="radio" name="mt" value="with" checked><span>شامل المواد</span></label><label><input type="radio" name="mt" value="without"><span>غير شامل المواد</span></label>
        </fieldset>
        <div class="sups" id="sups">
          <p class="sups-h"><b>الموردون الذين تفضّلهم</b><span>اخترنا لك الأشهر لكل مادة. اضغط لتغيّره وترى فرق السعر من أسعار السوق اليومية.</span></p>
          <details class="sdet"><summary class="ssum"><span class="sl"><small>الحديد</small><b class="sv"></b></span><span class="sp"></span></summary><fieldset class="sgrp"><legend class="sr">الحديد</legend><label class="sopt"><input type="radio" name="sp-steel" value="sabic" checked><span class="sn">سابك</span><span class="sd" data-pk="st_sabic"></span></label><label class="sopt"><input type="radio" name="sp-steel" value="watani"><span class="sn">الوطني</span><span class="sd" data-pk="st_watani"></span></label><label class="sopt"><input type="radio" name="sp-steel" value="ittifaq"><span class="sn">الاتفاق</span><span class="sd" data-pk="st_ittifaq"></span></label></fieldset></details>
          <details class="sdet"><summary class="ssum"><span class="sl"><small>الخرسانة</small><b class="sv"></b></span><span class="sp"></span></summary><fieldset class="sgrp"><legend class="sr">الخرسانة</legend><label class="sopt"><input type="radio" name="sp-concrete" value="gulf" checked><span class="sn">الخليج</span><span class="sd" data-pk="c_gulf"></span></label><label class="sopt"><input type="radio" name="sp-concrete" value="qanbar"><span class="sn">قنبر</span><span class="sd" data-pk="c_qanbar"></span></label><label class="sopt"><input type="radio" name="sp-concrete" value="shalawi"><span class="sn">الشلوي</span><span class="sd" data-pk="c_shalawi"></span></label><label class="sopt haddad" hidden><input type="radio" name="sp-concrete" value="haddad"><span class="sn">الحداد</span><span class="sd" data-pk="c_haddad"></span></label></fieldset></details>
          <details class="sdet"><summary class="ssum"><span class="sl"><small>الطابوق</small><b class="sv"></b></span><span class="sp"></span></summary><fieldset class="sgrp"><legend class="sr">الطابوق</legend><label class="sopt"><input type="radio" name="sp-block" value="manaratain" checked><span class="sn">المنارتين</span><span class="sd" data-pk="b_manaratain"></span></label><label class="sopt"><input type="radio" name="sp-block" value="gulf"><span class="sn">الخليج</span><span class="sd" data-pk="b_gulf"></span></label></fieldset></details>
          <details class="sdet"><summary class="ssum"><span class="sl"><small>المواسير</small><b class="sv"></b></span><span class="sp"></span></summary><fieldset class="sgrp"><legend class="sr">المواسير</legend><label class="sopt"><input type="radio" name="sp-pipe" value="nibro" checked><span class="sn">نيبرو</span><span class="sd" data-pk="p_nibro"></span></label><label class="sopt"><input type="radio" name="sp-pipe" value="bahrain"><span class="sn">البحرين بايب</span><span class="sd" data-pk="p_bahrain"></span></label><label class="sopt"><input type="radio" name="sp-pipe" value="agm"><span class="sn">AGM</span><span class="sd" data-pk="p_agm"></span></label></fieldset></details>
        </div>
        <fieldset class="chipq"><legend>عدد الأدوار</legend>
          <label><input type="radio" name="fl" value="g1a"><span>دور وملحق</span></label><label><input type="radio" name="fl" value="g2"><span>دوران</span></label><label><input type="radio" name="fl" value="g2a" checked><span>دوران وملحق</span></label><label><input type="radio" name="fl" value="g3"><span>ثلاثة أدوار</span></label>
        </fieldset>
        <fieldset class="chipq"><legend>مساحة الأرض</legend>
          <label><input type="radio" name="ld" value="l1"><span>أقل من 300 م²</span></label><label><input type="radio" name="ld" value="l2"><span>300 إلى 400 م²</span></label><label><input type="radio" name="ld" value="l3" checked><span>400 إلى 500 م²</span></label><label><input type="radio" name="ld" value="l4"><span>500 إلى 700 م²</span></label><label><input type="radio" name="ld" value="l5"><span>أكثر من 700 م²</span></label>
        </fieldset>
        <div class="budget"><label for="bud">ميزانيتك للعظم، شاملة الضريبة</label>
          <output id="bud-v" for="bud" aria-hidden="true"></output>
          <input type="range" id="bud" min="1" max="7" step="1" value="5">
          <div class="bud-ends" aria-hidden="true"><span>أقل</span><span>أكثر</span></div>
        </div>
      </div>
      <button class="btn red" type="button" data-go="spk" style="justify-content:center;width:100%">اعرض الباقات المناسبة</button>
      <button class="back" data-back>رجوع</button>
    </div>

    <div class="q" id="s-spk" hidden>
      <h2>باقات العظم</h2><p>رتّبناها حسب مشروعك وميزانيتك، ويبقى لك الاختيار.</p>
      <div class="rec-why"><p id="rec-why" aria-live="polite"></p><button class="btn ghost" type="button" data-go="p1" id="rec-p1" hidden>التنفيذ والإدارة بدون مواد</button></div>
      <button class="cmpb" type="button" data-cmp="str">أي باقة تناسبني؟ قارن الباقات الثلاث</button>
      <div class="fpks">
        <div class="fpk" data-pk="p1"><small>الباقة الأولى<span class="fitb"></span></small><h3>التنفيذ والإدارة</h3><p class="ad">تورّد المواد بنفسك، وينفّذ المقاول ويدير الموقع.</p>
          <ul class="ticks"><li>أنت تورّد المواد بنفسك</li><li>حصر كميات كل مرحلة قبل بدئها لتشتري بنفسك</li></ul>
          <details class="more"><summary>كل تفاصيل الباقة</summary><ul class="ticks"><li>حصر كميات كل مرحلة قبل بدئها، لتشتري المواد بنفسك</li><li>الهيكل الخرساني كاملاً: القواعد والرقاب والميد والأعمدة والأسقف والدرج</li><li>الطابوق المعزول للجدران الخارجية وطابوق الجدران الداخلية</li><li>السور الدائم والوارش وسترة السطح</li><li>سباكة وكهرباء العظم</li><li>المسامير والشنبر والفواصل وسلك الربط</li><li>السور المؤقت ولوحة المشروع من أول يوم</li><li>كاميرا للموقع تتابع منها العمل</li><li>اعتماد الاستشاري والتأمين على الحديد والشدّة قبل كل صبة</li><li>ضمان 10 سنوات حسب كود البناء السعودي</li></ul><p class="ex">غير مشمول: الحديد والخرسانة والطابوق (يوردها المالك)، وتجهيز الأرض، وإسناد جوانب الحفر، وماء الموقع وكهرباؤه والحراسة.</p></details>
          <button class="btn red" type="button" data-go="p1">اختر هذه الباقة</button></div>
        <div class="fpk" data-pk="p2"><small>الباقة الثانية<span class="fitb"></span></small><h3>التنفيذ والتوريد والإدارة</h3><p class="ad">يورّد المقاول المواد وينفّذ ويدير الموقع في عقد واحد.</p>
          <ul class="ticks"><li>المقاول يورّد كل المواد</li><li class="aj">إسناد جوانب الحفر</li><li>ماء الموقع وكهرباؤه والحراسة</li></ul>
          <details class="more"><summary>كل تفاصيل الباقة</summary><ul class="ticks"><li>توريد المواد: حديد سابك، والخرسانة الجاهزة، والطابوق</li><li class="aj">إسناد جوانب الحفر</li><li>ماء الموقع وكهرباؤه والحراسة</li><li>الهيكل الخرساني كاملاً: القواعد والرقاب والميد والأعمدة والأسقف والدرج</li><li>الطابوق المعزول للجدران الخارجية وطابوق الجدران الداخلية</li><li>السور الدائم والوارش وسترة السطح</li><li>سباكة وكهرباء العظم</li><li>المسامير والشنبر والفواصل وسلك الربط</li><li>السور المؤقت ولوحة المشروع من أول يوم</li><li>كاميرا للموقع تتابع منها العمل</li><li>اعتماد الاستشاري والتأمين على الحديد والشدّة قبل كل صبة</li><li>ضمان 10 سنوات حسب كود البناء السعودي</li></ul><p class="ex">غير مشمول: تجهيز الأرض (الحفر والإحلال والدفان)<span class="gn">، وإسناد جوانب الحفر (يُسعّر عند الحاجة)</span>.</p></details>
          <button class="btn red" type="button" data-go="p2">اختر هذه الباقة</button></div>
        <div class="fpk" data-pk="p3"><small>الباقة الثالثة<span class="fitb"></span></small><h3>تجهيز الأرض والتنفيذ والتوريد والإدارة</h3><p class="ad">يجهّز المقاول الأرض، ثم يورّد المواد وينفّذ ويدير الموقع.</p>
          <ul class="ticks"><li>كل ما في الباقة الثانية</li><li>الحفر والإحلال والدفان</li><li>دفان الحوش</li></ul>
          <details class="more"><summary>كل تفاصيل الباقة</summary><ul class="ticks"><li>الحفر</li><li>الإحلال والدفان داخل المبنى وحول القواعد</li><li>دفان الحوش</li><li>توريد المواد: حديد سابك، والخرسانة الجاهزة، والطابوق</li><li class="aj">إسناد جوانب الحفر</li><li>ماء الموقع وكهرباؤه والحراسة</li><li>الهيكل الخرساني كاملاً: القواعد والرقاب والميد والأعمدة والأسقف والدرج</li><li>الطابوق المعزول للجدران الخارجية وطابوق الجدران الداخلية</li><li>السور الدائم والوارش وسترة السطح</li><li>سباكة وكهرباء العظم</li><li>المسامير والشنبر والفواصل وسلك الربط</li><li>السور المؤقت ولوحة المشروع من أول يوم</li><li>كاميرا للموقع تتابع منها العمل</li><li>اعتماد الاستشاري والتأمين على الحديد والشدّة قبل كل صبة</li><li>ضمان 10 سنوات حسب كود البناء السعودي</li></ul><p class="ex gn">غير مشمول: إسناد جوانب الحفر (يُسعّر عند الحاجة).</p></details>
          <button class="btn red" type="button" data-go="p3">اختر هذه الباقة</button></div>
      </div>
      <p class="fnote">وفي الباقات الثلاث: الهيكل الخرساني كاملاً، والطابوق، والسور الدائم والوارش، وسباكة وكهرباء العظم، وكاميرا للموقع، وضمان 10 سنوات.</p><p class="fnote">ولا يشمل السعر في كل الباقات: عزل الممبرين، والرسوم الحكومية، ورسوم شركتي الماء والكهرباء.</p>
      <button class="back" data-back>رجوع</button>
    </div>

    <div class="q" id="s-fin" hidden>
      <h2>كيف تريد التشطيب؟</h2><p>تشطيب المبنى كاملاً، أو بنود محددة فقط.</p>
      <div class="opts">
        <button class="opt" data-go="finpk"><b>التشطيب الكامل مع المواد</b><span>خمس باقات تختار منها، تشمل المواد والتنفيذ والإدارة.</span>{ARROW}</button>
        <button class="opt" data-go="fin"><b>التشطيب الكامل بدون مواد</b><span>مصنعية فقط: التنفيذ والإدارة، والمواد من المالك.</span>{ARROW}</button>
        <button class="opt" data-go="items"><b>بنود محددة</b><span>بند واحد أو أكثر، مع المواد أو بدونها.</span>{ARROW}</button>
      </div>
      <button class="back" data-back>رجوع</button>
    </div>

    <div class="q" id="s-items" hidden>
      <h2>اختر البنود</h2><p>اختر بنداً واحداً أو أكثر.</p>
      <div class="chk" id="items">
        <label><input type="checkbox" value="elec"><span>الكهرباء</span></label>
        <label><input type="checkbox" value="plumb"><span>السباكة</span></label>
        <label><input type="checkbox" value="plaster"><span>اللياسة</span></label>
        <label><input type="checkbox" value="tile"><span>البلاط</span></label>
        <label><input type="checkbox" value="paint"><span>الدهان</span></label>
        <label><input type="checkbox" value="gypsum"><span>الجبس</span></label>
        <label><input type="checkbox" value="insul"><span>العزل</span></label>
      </div>
      <fieldset class="matq"><legend>من يورّد المواد؟</legend>
        <label><input type="radio" name="mat" value="company"><span>المقاول يورّدها</span></label>
        <label><input type="radio" name="mat" value="owner"><span>أنا أورّدها (مصنعية فقط)</span></label>
      </fieldset>
      <p class="err" id="items-err" role="alert"></p>
      <button class="btn red" type="button" id="items-go" style="justify-content:center;width:100%">متابعة</button>
      <button class="back" data-back>رجوع</button>
    </div>

    <div class="q" id="s-finpk" hidden>
      <h2>اختر باقة التشطيب</h2><p>الباقات الخمس تشمل المواد والتنفيذ والإدارة. كل باقة تشمل ما في التي قبلها وتضيف عليها.</p>
      <button class="cmpb" type="button" data-cmp="fin">أي باقة تناسبني؟ قارن الباقات الخمس</button>
      <div class="fpks">
        <div class="fpk"><h3>الباقة الأساسية</h3>
          <ul class="ticks"><li>الكهرباء والسباكة بالمواد</li><li>اللياسة والدهان والجبس بالمواد</li><li>العزل بالمواد</li><li>تركيب البلاط مع مواد التسوية</li></ul>
          <p class="ex">غير مشمول: البلاط واللاصق والترويب (يوفرها المالك).</p>
          <button class="btn red" type="button" data-go="f1">اختر الباقة الأساسية</button></div>
        <div class="fpk"><h3>الباقة المتقدمة</h3><p class="ad">كل ما في الأساسية، وتضيف:</p>
          <ul class="ticks"><li>مواد البلاط الداخلي والدرج</li><li>الأبواب الداخلية</li><li>النوافذ</li><li>ماء الموقع وكهرباؤه</li></ul>
          <button class="btn red" type="button" data-go="f2">اختر الباقة المتقدمة</button></div>
        <div class="fpk"><h3>الباقة المتميزة</h3><p class="ad">كل ما في المتقدمة، وتضيف:</p>
          <ul class="ticks"><li>مواد البلاط الخارجي</li><li>الأبواب الخارجية والبوابات</li></ul>
          <button class="btn red" type="button" data-go="f3">اختر الباقة المتميزة</button></div>
        <div class="fpk"><h3>الباقة الفاخرة</h3><p class="ad">كل ما في المتميزة، وتضيف:</p>
          <ul class="ticks"><li>المطابخ</li><li>أنظمة التيار الخفيف</li><li>التجهيزات الداخلية</li><li>الأعمال الخارجية</li></ul>
          <button class="btn red" type="button" data-go="f4">اختر الباقة الفاخرة</button></div>
        <div class="fpk"><h3>الباقة الشاملة</h3><p class="ad">كل ما في الفاخرة، وتضيف:</p>
          <ul class="ticks"><li>المصعد</li><li>أعمال الديكور</li><li>المسبح إن وُجد في المخططات</li></ul>
          <button class="btn red" type="button" data-go="f5">اختر الباقة الشاملة</button></div>
      </div>
      <p class="fnote">التكييف غير مشمول في الباقات، ويُضاف عند الطلب. ستصلك تفاصيل الباقة ومواصفات موادها مع عرض السعر.</p>
      <button class="back" data-back>رجوع</button>
    </div>

    <div class="q" id="s-info" hidden>
      <div class="sumc"><div class="sumh"><div><small>طلبك</small><h3 id="rec-t"></h3></div><button class="chg" type="button" data-back>تغيير</button></div><ul class="sumchips" id="rec-l"></ul></div>
      <form class="ask" id="info" novalidate>
        <div class="askh"><h3>بيانات التواصل</h3><p>لنرسل لك السعر ورابطاً تتابع فيه طلبك.</p></div>
        <div class="two-f"><div class="field"><label for="w-name">الاسم</label><input id="w-name" name="name" autocomplete="given-name" aria-describedby="e-name" required><p class="ferr" id="e-name"></p></div><div class="field"><label for="w-fam">اسم العائلة</label><input id="w-fam" name="fam" autocomplete="family-name" aria-describedby="e-fam" required><p class="ferr" id="e-fam"></p></div></div>
        <div class="field"><label for="w-phone">رقم الجوال</label>
          <div class="tel" dir="ltr"><span aria-hidden="true">+966</span><input id="w-phone" name="phone" inputmode="numeric" autocomplete="tel-national" placeholder="5X XXX XXXX" maxlength="12" aria-describedby="h-phone e-phone" required></div>
          <p class="hint" id="h-phone">نتواصل معك عبر واتساب على هذا الرقم.</p><p class="ferr" id="e-phone"></p></div>
        <fieldset class="field chipq"><legend>موقع المشروع</legend>
          <label><input type="radio" name="city" value="الخبر"><span>الخبر</span></label><label><input type="radio" name="city" value="الدمام"><span>الدمام</span></label><label><input type="radio" name="city" value="الظهران"><span>الظهران</span></label><label><input type="radio" name="city" value="القطيف"><span>القطيف</span></label><label><input type="radio" name="city" value="سيهات"><span>سيهات</span></label><label><input type="radio" name="city" value="صفوى"><span>صفوى</span></label><label><input type="radio" name="city" value="تاروت"><span>تاروت</span></label><label><input type="radio" name="city" value=""><span>مدينة أخرى</span></label>
        </fieldset>
        <div class="two-f"><div class="field" id="f-city" hidden><label for="w-city">المدينة</label><input id="w-city" name="city2" autocomplete="address-level2" aria-describedby="e-city"><p class="ferr" id="e-city"></p></div><div class="field"><label for="w-loc" id="l-loc">الحي</label><input id="w-loc" name="loc" autocomplete="address-level3" placeholder="مثال: الشراع" aria-describedby="e-loc" required><p class="ferr" id="e-loc"></p></div></div>
        <details class="addnote"><summary>أضف ملاحظة (اختياري)</summary><div class="field"><label for="w-note" class="sr">ملاحظة</label><textarea id="w-note" name="note" placeholder="أي تفاصيل تفيد المهندس، مثل منسوب الأرض أو موعد البدء المتوقع"></textarea></div></details>
        <div class="hp" aria-hidden="true"><label>اتركه فارغاً<input name="hp" tabindex="-1" autocomplete="off"></label></div>
        <p class="err" id="info-err" role="alert"></p>
        <button class="btn red" type="submit" style="justify-content:center">التالي: رفع المخططات</button>
        <ol class="next"><li>ترفع مخططاتك</li><li>يراجعها المهندس ويسعّر مشروعك</li><li>يصلك السعر خلال 24 ساعة</li></ol>
        <p class="fine">نستخدم بياناتك للتواصل بخصوص طلبك فقط. <a href="../index.html#privacy">الخصوصية</a></p>
      </form>
      <button class="back" data-back>رجوع</button>
    </div>

    <div class="q" id="s-files" hidden>
      <h2>ارفع المخططات</h2><p>ملف لكل مخطط: PDF أو DWG أو صورة، حتى 15 ميجا للملف.</p>
      <div class="cnt"><b id="cnt"></b><span class="bar2"><i id="cnt-bar"></i></span></div>
      <ul class="slots" id="slots"></ul>
      <p class="err" id="files-err" role="alert"></p>
      <button class="btn red" id="send" type="button" style="justify-content:center;width:100%" disabled>أرسل الطلب</button>
      <p class="fine" style="margin-top:var(--s-2)">ما ليس عندك الآن أرسله لاحقاً على واتساب، ونكمل التسعير بما وصلنا.</p>
      <button class="back" data-back>رجوع</button>
    </div>

    <div class="q done" id="s-done" hidden>
      <p class="big">وصل طلبك، شكراً لك.</p>
      <p>رقم طلبك</p><span class="no" id="done-no"></span>
      <ol class="nextd"><li><b>يراجع المهندس مخططاتك</b><span>يبدأ اليوم في أيام العمل</span></li><li><b>يتواصل معك فريق العناية بالعملاء بالسعر</b><span id="done-when">خلال 24 ساعة</span></li><li><b>تجد السعر في صفحة طلبك</b><span>مع خطوات طلبك أولاً بأول</span></li></ol>
      <p id="done-t" style="color:var(--muted);max-width:34em;margin:0 auto var(--s-6)"></p>
      <a class="btn red" id="done-track" href="#" hidden style="margin:0 var(--s-2) var(--s-2)">تابع طلبك</a><a class="btn ghost" href="index.html">العودة للرئيسية</a>
    </div>
    <dialog class="cmpd" id="cmpd" aria-labelledby="cmpd-t"><div class="cmpd-in"><div class="cmpd-h"><div><h3 id="cmpd-t"></h3><p id="cmpd-s"></p></div><button class="cmpx" type="button" id="cmpd-x" aria-label="إغلاق المقارنة">إغلاق</button></div><div class="cmpw"><table class="cmpt" id="cmpd-tb"></table></div><p class="cmpc" id="cmpd-c"></p></div></dialog>
    <div class="cfg" id="cfg" hidden><div class="cfg-in"><div class="cfg-l" id="cfg-l"></div><a class="cfg-h" id="cfg-h" href="https://wa.me/966573763445" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 8 19.4z"/></svg><span>مساعدة</span></a></div></div>
  </div>
</section>
"""
PRICE_JS = r"""
(function(){
var API='https://zkbwrgulnsycqqfbwkee.supabase.co/functions/v1/bird-webhook/web-lead';
var AJ=false,SHR='ماء الموقع وكهرباؤه والحراسة';
function segSet(h){AJ=/[أاإآ]\s*جيال|ajyal/i.test(h||'');var t=AJ?'إسناد جوانب الحفر وماء الموقع وكهرباؤه والحراسة':'ماء الموقع وكهرباؤه والحراسة';PK.p2.l[1]=t;PK.p3.l[2]=t;document.querySelector('.fpks').classList.toggle('ajyal',AJ)}
var PK={p1:{t:'التنفيذ والإدارة',l:['تورّد المواد بنفسك','المقاول ينفّذ ويدير الموقع','حصر كميات كل مرحلة قبل بدئها'],need:['arch','str']},
 p2:{t:'التنفيذ والتوريد والإدارة',l:['المقاول يورّد المواد وينفّذ',SHR,'يبدأ من القواعد'],need:['arch','str','soil']},
 p3:{t:'تجهيز الأرض والتنفيذ والتوريد والإدارة',l:['الحفر والإحلال والدفان','المقاول يورّد المواد وينفّذ',SHR],need:['arch','str','soil']},
 fin:{t:'التشطيب الكامل — مصنعية',l:['التنفيذ والإدارة','المواد من المالك','المصنعية بالمتر المربع أو بالنقطة'],need:['arch']},
 fi:{t:'بنود تشطيب محددة',l:[],need:['arch']},
 f1:{t:'التشطيب — الباقة الأساسية',l:['الكهرباء والسباكة واللياسة والدهان والجبس والعزل بالمواد','تركيب البلاط مع مواد التسوية','البلاط واللاصق والترويب يوفرها المالك'],need:['arch']},
 f2:{t:'التشطيب — الباقة المتقدمة',l:['كل ما في الأساسية','مواد البلاط الداخلي والدرج','الأبواب الداخلية والنوافذ، وماء الموقع وكهرباؤه'],need:['arch']},
 f3:{t:'التشطيب — الباقة المتميزة',l:['كل ما في المتقدمة','مواد البلاط الخارجي','الأبواب الخارجية والبوابات'],need:['arch']},
 f4:{t:'التشطيب — الباقة الفاخرة',l:['كل ما في المتميزة','المطابخ وأنظمة التيار الخفيف','التجهيزات الداخلية والأعمال الخارجية'],need:['arch']},
 f5:{t:'التشطيب — الباقة الشاملة',l:['كل ما في الفاخرة','المصعد وأعمال الديكور','المسبح إن وُجد في المخططات'],need:['arch']}};
var DOC={arch:'المخطط المعماري',str:'المخطط الإنشائي',archstr:'المعماري والإنشائي معاً',soil:'تقرير فحص التربة',elec:'مخطط الكهرباء',plumb:'مخطط السباكة',photos:'صور الموقع',other:'ملف آخر'};
var steps=[].slice.call(document.querySelectorAll('.steps li')),hist=[],pkg=null,token=null,no=null,files=[];
var $=function(id){return document.getElementById(id)};
var STEP={'s-use':0,'s-have':0,'s-strpk':0,'s-spk':0,'s-fin':0,'s-finpk':0,'s-items':0,'s-info':1,'s-files':2,'s-done':3};
function show(id,push){var tw=document.getElementById('tw');if(tw)tw.hidden=WORK==='fin'&&id!=='s-use'&&id!=='s-have';document.querySelectorAll('.q').forEach(function(q){q.hidden=q.id!==id});if(push!==false)hist.push(id);var k=STEP[id];steps.forEach(function(s,i){s.className=i<=k||k===3?'on':i===k+1?'cur':''});var X=['بدأت طلبك. اختر ما يناسبك، والسعر يصلك بعد مراجعة مخططاتك.','قطعت نصف الطريق. بقي بياناتك ثم المخططات.','الخطوة الأخيرة. ارفع المخططات وأرسل طلبك.',''];$('stepx').textContent=X[k]||'';CUR=id;if(window.cfgSync)cfgSync();var h=$(id).querySelector('h2,h3,.big');if(h){h.setAttribute('tabindex','-1');h.focus({preventScroll:true})}scrollTo({top:0,behavior:'smooth'})}
var FLT={g1a:'دور وملحق',g2:'دوران',g2a:'دوران وملحق',g3:'ثلاثة أدوار'},LDT={l1:'أرض أقل من 300 م²',l2:'أرض 300 إلى 400 م²',l3:'أرض 400 إلى 500 م²',l4:'أرض 500 إلى 700 م²',l5:'أرض أكثر من 700 م²'};
function pick(p){pkg=p;$('rec-t').textContent=PK[p].t;var c=FITSEEN&&/^p[123]$/.test(p)&&FITV?[FITV.mat==='without'?'غير شامل المواد':'شامل المواد',FLT[FITV.floors],LDT[FITV.land]]:PK[p].l;if(USE)c=[USET[USE]].concat(c);var pc=FITSEEN&&/^p[123]$/.test(p)?document.querySelector('[name=pcity]:checked'):null,cf=document.querySelector('#info fieldset.chipq');var fc=$('f-city'),wc=$('w-city');if(pc){cf.hidden=true;fc.hidden=false;wc.value=pc.value;wc.readOnly=!!pc.value;wc.placeholder=pc.value?'':'مثال: الجبيل';$('l-loc').textContent='الحي';$('w-loc').placeholder='مثال: الشراع';if(pc.value)c.push(pc.value);var ph0=$('w-phood').value.trim();if(ph0&&!$('w-loc').value.trim())$('w-loc').value=ph0}else{cf.hidden=false;fc.hidden=true}$('rec-l').innerHTML=c.map(function(x){return '<li>'+x+'</li>'}).join('');show('s-info')}
document.querySelectorAll('[data-use]').forEach(function(b){b.addEventListener('click',function(){USE=b.dataset.use;WORK=null;show('s-have')})});
document.querySelectorAll('[data-go]').forEach(function(b){b.addEventListener('click',function(){var g=b.dataset.go;if(g==='land'){WORK='str';FITSEEN=1;show('s-strpk')}else if(g==='spk'){var pc=document.querySelector('[name=pcity]:checked'),hd=$('w-phood').value.trim();$('e-pcity').textContent=pc?'':'اختر موقع المشروع';$('e-phood').textContent=hd?'':'اكتب اسم الحي';if(!pc){document.querySelector('[name=pcity]').focus();return}if(!hd){$('w-phood').focus();return}segSet(hd);show('s-spk')}else if(g==='finq'){WORK='fin';FITSEEN=0;show('s-fin')}else if(g==='finpk')show('s-finpk');else if(g==='items')show('s-items');else pick(g)})});
var FL={g1a:0.9,g2:1.2,g2a:1.5,g3:1.8},LD={l1:250,l2:350,l3:450,l4:600,l5:800};
var BU=[['b1','أقل من 300 ألف',300e3],['b2','300 إلى 450 ألف',450e3],['b3','450 إلى 600 ألف',600e3],['b4','600 إلى 800 ألف',800e3],['b5','800 ألف إلى مليون',1e6],['b6','مليون إلى 1.3 مليون',1.3e6],['b7','أكثر من 1.3 مليون',Infinity]];
// rough per comparison m², incl. VAT, from our own package quotes (internal; never shown): package 2 ≈ 1,050; package 3 ≈ +6% (ground preparation and yard backfill)
var RATE={p1:370,p2:1050,p3:1115},FITV=null,FITSEEN=0;
var WHY={p1:'تورّد المواد بنفسك، وينفّذ المقاول ويدير الموقع، ويسلّمك حصر كميات كل مرحلة قبل بدئها. وإن رأيت أن ميزانيتك تكفي، فالباقتان الثانية والثالثة تشملان المواد.',p3:'ميزانيتك تكفي الباقة الأشمل: يجهّز المقاول الأرض ويورّد المواد، وتستلم الهيكل جاهزاً من الأرض إلى السطح.',p2:'ميزانيتك تكفي التوريد والتنفيذ: يورّد المقاول المواد ويتابعها، وترتاح من شرائها وتنسيقها.',none:'ميزانيتك أقل من تقديرنا لمشروع بهذا الحجم مع المواد. يمكنك اختيار التنفيذ والإدارة بدون مواد، أو الباقة الأقرب ويساعدك فريق العناية بالعملاء في الخيارات.'};
var USE=null,USET={home:'بيت للسكن',commercial:'مشروع تجاري'},QAT=['القطيف','سيهات','صفوى','تاروت'];
function supOf(){var o={};['steel','concrete','block','pipe'].forEach(function(k){var r=document.querySelector('[name=sp-'+k+']:checked');o[k]=r?r.value:''});return o}
var PRICES={};fetch('https://zkbwrgulnsycqqfbwkee.supabase.co/functions/v1/bird-webhook/prices').then(function(r){return r.ok?r.json():null}).then(function(d){if(d&&d.items)d.items.forEach(function(x){PRICES[x.k]=x});supDeltas()}).catch(function(){});
function nf(n){return Number(n).toLocaleString('en-US',{maximumFractionDigits:2})}
function supDeltas(){[].slice.call(document.querySelectorAll('.sgrp')).forEach(function(g){var sel=g.querySelector('input:checked');var base=sel&&PRICES[sel.parentNode.querySelector('.sd').dataset.pk];
 var dt=g.closest('.sdet');if(dt&&sel){dt.querySelector('.sv').textContent=sel.parentNode.querySelector('.sn').textContent;dt.querySelector('.sp').innerHTML=base?nf(base.p)+' <span class="sar">⃁</span> / '+base.u:''}
 [].slice.call(g.querySelectorAll('.sopt')).forEach(function(l){var sd=l.querySelector('.sd'),p=PRICES[sd.dataset.pk];if(!p){sd.textContent='';return}
  if(l.querySelector('input').checked)sd.innerHTML=nf(p.p)+' <span class="sar">⃁</span> / '+p.u;
  else if(base){var df=Math.round((p.p-base.p)*100)/100;sd.innerHTML=df===0?'نفس السعر':'<bdi dir="ltr">'+(df>0?'+':'−')+nf(Math.abs(df))+'</bdi> <span class="sar">⃁</span>'}
  else sd.innerHTML=nf(p.p)+' <span class="sar">⃁</span> / '+p.u})})}
document.querySelectorAll('.sgrp input').forEach(function(i){i.addEventListener('change',supDeltas)});
function fitCalc(){var mt=(document.querySelector('[name=mt]:checked')||{}).value,fl=(document.querySelector('[name=fl]:checked')||{}).value,ld=(document.querySelector('[name=ld]:checked')||{}).value,bi=+$('bud').value-1,b=BU[bi];
 var land=LD[ld],area=land*FL[fl]+4*Math.sqrt(land)+0.12*land+18,rec=null;
 $('bud-v').textContent=b[1];$('bud').setAttribute('aria-valuetext',b[1]);
 ['p1','p2','p3'].forEach(function(k){var e=area*RATE[k],st=e<=b[2]?'ok':e<=b[2]*1.15?'near':'over';if(st==='ok'&&k!=='p1'&&mt==='with')rec=k;
  var c=document.querySelector('.fpk[data-pk='+k+']');c.dataset.st=st;var t=c.querySelector('.fitb');t.className='fitb '+st;t.textContent=st==='ok'?'ضمن ميزانيتك':st==='near'?'قريبة من ميزانيتك':'أعلى من ميزانيتك'});
 if(mt==='without')rec='p1';document.querySelectorAll('#s-spk .fpk').forEach(function(c){var r=c.dataset.pk===rec;c.classList.toggle('hl',r);if(r){var t=c.querySelector('.fitb');t.className='fitb rec';t.textContent='نقترحها لك'}});
 $('rec-why').textContent=WHY[rec||'none'];$('rec-p1').hidden=!!rec||mt==='without';var pc=(document.querySelector('[name=pcity]:checked')||{}).value;if(pc!==undefined)$('e-pcity').textContent='';$('sups').hidden=mt!=='with';var hd=document.querySelector('.haddad');var near=QAT.indexOf(pc)>=0;hd.hidden=!near;if(!near&&hd.querySelector('input').checked){document.querySelector('[name=sp-concrete][value=gulf]').checked=true}
 FITV={mat:mt,floors:fl,land:ld,budget:b[0],rec:rec,sup:mt==='with'?supOf():undefined};supDeltas();if(window.cfgSync)cfgSync()}
document.querySelectorAll('#s-strpk input').forEach(function(i){i.addEventListener('input',fitCalc);i.addEventListener('change',fitCalc)});fitCalc();
var sel={items:[],mat:''};var IT={elec:'الكهرباء',plumb:'السباكة',plaster:'اللياسة',tile:'البلاط',paint:'الدهان',gypsum:'الجبس',insul:'العزل'};
$('s-items').addEventListener('change',function(){$('items-err').textContent=''});$('items-go').addEventListener('click',function(){var it=[].slice.call(document.querySelectorAll('#items input:checked')).map(function(i){return i.value});var m=document.querySelector('.matq input:checked');var e=$('items-err');e.textContent='';
 if(!it.length)return e.textContent='اختر بنداً واحداً على الأقل';if(!m)return e.textContent='اختر من يورّد المواد';
 sel={items:it,mat:m.value};PK.fi.l=[it.map(function(k){return IT[k]}).join('، '),m.value==='company'?'مع المواد: المقاول يورّد وينفّذ':'مصنعية فقط: المواد من المالك'];pick('fi')});
document.querySelectorAll('[data-back]').forEach(function(b){b.addEventListener('click',function(){hist.pop();show(hist.pop()||'s-use')})});
function call(body){return fetch(API,{method:'POST',headers:Object.assign({'content-type':'application/json'},token?{'x-form-token':token}:{}),body:JSON.stringify(body)}).then(function(r){return r.json().catch(function(){return {}}).then(function(j){j._s=r.status;return j})})}
document.querySelectorAll('[name=city]').forEach(function(r){r.addEventListener('change',function(){var o=r.value==='';$('l-loc').textContent=o?'المدينة والحي':'الحي';$('w-loc').placeholder=o?'مثال: الجبيل، الفناتير':'مثال: الشراع';$('w-loc').focus()})});
function ferr(id,m){var e=$('e-'+id);e.textContent=m||'';e.parentNode.classList.toggle('bad',!!m);return !!m}
$('info').addEventListener('submit',function(e){e.preventDefault();var f=e.target,v=function(n){return (f.elements[n].value||'').trim()};var err=$('info-err');err.textContent='';
 var ph=v('phone').replace(/[\s-]/g,'').replace(/[٠-٩]/g,function(c){return '٠١٢٣٤٥٦٧٨٩'.indexOf(c)}).replace(/^(\+?966|0)/,''),city=(f.querySelector('[name=city]:checked')||{value:null}).value,bad=0;
 bad+=ferr('name',v('name').length<2?'اكتب اسمك':'');bad+=ferr('fam',v('fam').length<2?'اكتب اسم العائلة':'');
 bad+=ferr('phone',/^5\d{8}$/.test(ph)?'':'اكتب رقم جوال سعودي من 9 أرقام يبدأ بـ 5');
 var pre=!$('f-city').hidden;if(pre){city=v('city2');bad+=ferr('city',city.length<2?'اكتب المدينة':'');bad+=ferr('loc',v('loc').length<2?'اكتب اسم الحي':'')}else bad+=ferr('loc',city===null?'اختر موقع المشروع أولاً':v('loc').length<2?(city?'اكتب اسم الحي':'اكتب المدينة والحي'):'');
 if(bad){var fe=f.querySelector('.bad input');if(fe)fe.focus();return}
 var loc=city?v('loc')+'، '+city:v('loc');
 var btn=f.querySelector('button[type=submit]');btn.disabled=true;btn.textContent='جاري الحفظ…';
 call({op:'start',use:USE||undefined,pkg:pkg,fit:FITSEEN&&/^p[123]$/.test(pkg)?FITV:undefined,items:pkg==='fi'?sel.items:undefined,mat:pkg==='fi'?sel.mat:undefined,name:v('name')+' '+v('fam'),phone:'0'+ph,loc:loc,note:v('note'),hp:v('hp')}).then(function(j){btn.disabled=false;btn.textContent='التالي: رفع المخططات';
  if(j._s!==200||!j.token){err.textContent=j.error||'تعذّر الحفظ — حاول مرة أخرى';return}
  token=j.token;no=j.no;drawSlots();show('s-files')}).catch(function(){btn.disabled=false;btn.textContent='التالي: رفع المخططات';err.textContent='تعذّر الاتصال — تحقق من الإنترنت وحاول مرة أخرى'})});
function guess(n){n=n.toLowerCase();var a=/arch|معمار/.test(n),s=/(^|[^a-z])str|structur|انشا|إنشا/.test(n);if(a&&s)return 'archstr';if(a)return 'arch';if(s)return 'str';if(/soil|geotech|تربة|تربه/.test(n))return 'soil';if(/elec|كهرب/.test(n))return 'elec';if(/plm|plumb|سباك/.test(n))return 'plumb';if(/\.(jpe?g|png|webp|heic)$/.test(n))return 'photos';return 'other'}
var SLOTS={p1:['arch','str','elec','plumb','soil'],p2:['arch','str','soil','elec','plumb'],p3:['arch','str','soil','elec','plumb']},OPT={p1:['soil']},later={};
function slotsOf(){return (SLOTS[pkg]||['arch','elec','plumb']).concat(['other'])}
function reqOf(){return slotsOf().filter(function(k){return k!=='other'&&(OPT[pkg]||[]).indexOf(k)<0})}
function covered(k){return files.some(function(f){return f.ok&&(f.kind===k||(f.kind==='archstr'&&(k==='arch'||k==='str')))})}
function drawSlots(){$('slots').innerHTML=slotsOf().map(function(k){var req=reqOf().indexOf(k)>=0;
 return '<li class="slot" data-k="'+k+'"><div class="slot-h"><b>'+(k==='other'?'ملفات أخرى':DOC[k])+'</b><small></small></div><ul class="sfiles"></ul><div class="slot-a"><label class="up"><input type="file" multiple accept=".pdf,.dwg,.dxf,.jpg,.jpeg,.png,.webp,.heic" hidden data-k="'+k+'"><span>ارفع</span></label>'+(req?'<button class="lt" type="button" data-later="'+k+'">ليس عندي الآن</button>':'')+(k==='arch'?'<label class="both"><input type="checkbox" id="both"> الملف فيه الإنشائي أيضاً</label>':'')+'</div></li>'}).join('');
 [].slice.call($('slots').querySelectorAll('input[type=file]')).forEach(function(inp){inp.addEventListener('change',function(e){add(e.target.files,inp.dataset.k);e.target.value=''})});
 [].slice.call($('slots').querySelectorAll('[data-later]')).forEach(function(bt){bt.addEventListener('click',function(){var k=bt.dataset.later;later[k]=!later[k];need()})});
 [].slice.call($('slots').querySelectorAll('.slot')).forEach(function(li){['dragenter','dragover'].forEach(function(t){li.addEventListener(t,function(e){e.preventDefault();li.classList.add('over')})});['dragleave','drop'].forEach(function(t){li.addEventListener(t,function(e){e.preventDefault();li.classList.remove('over')})});li.addEventListener('drop',function(e){if(e.dataTransfer&&e.dataTransfer.files)add(e.dataTransfer.files,li.dataset.k)})});
 need()}
function need(){var req=reqOf(),done=req.filter(covered).length;
 [].slice.call(document.querySelectorAll('.slot')).forEach(function(li){var k=li.dataset.k,c=k==='other'?files.some(function(f){return f.ok&&f.kind==='other'}):covered(k),lt=!c&&later[k];
  li.classList.toggle('ok',c);li.classList.toggle('later',!!lt);li.querySelector('small').textContent=c?(k==='str'&&!files.some(function(f){return f.ok&&f.kind==='str'})?'✓ ضمن ملف المعماري':'✓ وصل'):lt?'ترسله لاحقاً':k==='other'?'اختياري':(OPT[pkg]||[]).indexOf(k)>=0?'إن وجد':'';
  var b=li.querySelector('[data-later]');if(b){b.hidden=c;b.textContent=lt?'تراجع':'ليس عندي الآن'}
  var up=li.querySelector('.up span');if(up)up.textContent=c?'أضف ملفاً':'ارفع'});
 $('cnt').textContent=done+' من '+req.length+' وصلت';$('cnt-bar').style.width=Math.round(100*done/req.length)+'%';
 var ok=files.some(function(f){return f.ok}),busy=files.some(function(f){return f.busy});$('send').disabled=!ok||busy;$('send').textContent=done===req.length?'أرسل الطلب':'أرسل الموجود'}
function add(list,k){[].slice.call(list).forEach(function(file){
 var kk=k==='arch'&&$('both')&&$('both').checked?'archstr':k==='other'?guess(file.name):k;if(k==='other'&&['arch','str','archstr','soil','elec','plumb'].indexOf(kk)>=0)kk='other';
 var f={file:file,kind:kk,busy:true,ok:false},li=document.createElement('li');
 li.innerHTML='<span class="nm"></span><span class="bar2"><i></i></span><span class="st">جاري الرفع…</span>';
 li.querySelector('.nm').textContent=file.name;f.li=li;files.push(f);document.querySelector('.slot[data-k="'+k+'"] .sfiles').appendChild(li);need();
 queue=queue.then(function(){return up(f)});})}
var queue=Promise.resolve();
function up(f){var st=f.li.querySelector('.st'),bar=f.li.querySelector('.bar2 i');
 if(!/\.(pdf|dwg|dxf|jpe?g|png|webp|heic)$/i.test(f.file.name)){f.busy=false;st.textContent='نوع غير مدعوم — PDF أو DWG أو صور';st.className='st bad';need();return}
 if(f.file.size>15*1024*1024){f.busy=false;st.textContent='أكبر من 15 ميجا — أرسله على واتساب 0573763445';st.className='st bad';need();return}
 bar.style.width='30%';
 return new Promise(function(res){var rd=new FileReader();rd.onload=function(){bar.style.width='60%';var b64=String(rd.result).split(',')[1]||'';
  call({op:'file',file:{name:f.file.name,data:b64,kind:f.kind}}).then(function(j){f.busy=false;if(j._s===200){f.ok=true;f.i=j.i;bar.style.width='100%';st.textContent='تم الرفع';st.className='st ok'}else{st.textContent=j.error||'تعذّر الرفع';st.className='st bad'}need();res()}).catch(function(){f.busy=false;st.textContent='تعذّر الرفع — تحقق من الإنترنت';st.className='st bad';need();res()})};
  rd.onerror=function(){f.busy=false;st.textContent='تعذّر قراءة الملف';st.className='st bad';need();res()};rd.readAsDataURL(f.file)})}
$('send').addEventListener('click',function(){var b=this,err=$('files-err');err.textContent='';b.disabled=true;b.textContent='جاري الإرسال…';
 queue.then(function(){return call({op:'done',kinds:files.filter(function(f){return f.ok}).map(function(f){return {i:f.i,kind:f.kind}})})}).then(function(j){b.textContent='أرسل الطلب';if(j._s!==200){b.disabled=false;err.textContent=j.error||'تعذّر الإرسال — حاول مرة أخرى';return}
  $('done-no').textContent=j.no;$('done-when').textContent=(j.promise||'خلال 24 ساعة')+' إن شاء الله';$('done-t').textContent=j.missing&&j.missing.length?'ونتواصل معك بخصوص ما لم يصلنا: '+j.missing.join('، ')+'.':'';var dt=$('done-track');if(j.track){dt.href=j.track;dt.hidden=false;$('done-t').textContent+=(j.missing&&j.missing.length?' ':'')+'احفظ رابط «تابع طلبك»: فيه السعر وخطوات طلبك.'}show('s-done')}).catch(function(){b.disabled=false;b.textContent='أرسل الطلب';err.textContent='تعذّر الاتصال — حاول مرة أخرى'})});

var WORK=null,CUR='s-use',CFGX=false,BUDT={b1:'أقل من 300 ألف',b2:'300 إلى 450 ألف',b3:'450 إلى 600 ألف',b4:'600 إلى 800 ألف',b5:'800 ألف إلى مليون',b6:'مليون إلى 1.3 مليون',b7:'أكثر من 1.3 مليون'};
function supName(k){var r=document.querySelector('[name=sp-'+k+']:checked');return r?r.parentNode.querySelector('.sn').textContent:''}
function cfgChips(){var c=[];if(USE)c.push(USET[USE]);if(WORK)c.push(WORK==='str'?'العظم':'التشطيبات');
 if(WORK==='str'&&FITV&&CUR!=='s-have'){var pc=document.querySelector('[name=pcity]:checked');if(pc&&pc.value)c.push(pc.value);c.push(FITV.mat==='without'?'غير شامل المواد':'شامل المواد');
  if(FITV.mat==='with')c.push('حديد '+supName('steel'),'خرسانة '+supName('concrete'),'طابوق '+supName('block'),'مواسير '+supName('pipe'));c.push(FLT[FITV.floors],LDT[FITV.land],'ميزانية '+BUDT[FITV.budget])}
 return c}
window.cfgSync=function(){var bar=$('cfg'),l=$('cfg-l');if(!bar)return;var off=CUR==='s-done';bar.hidden=off;document.body.classList.toggle('has-cfg',!off);if(off)return;
 var c=(CUR==='s-info'||CUR==='s-files')?[]:cfgChips();
 l.innerHTML=c.length?'<small>اختيارك حتى الآن</small><ul class="cfg-c"></ul>':'<p>'+(CUR==='s-info'||CUR==='s-files'?'عندك سؤال عن طلبك؟':'تحتاج مساعدة في الاختيار؟')+'</p><small>فريق العناية بالعملاء على واتساب</small>';
 if(c.length){var ul=l.querySelector('ul');ul.classList.toggle('all',CFGX);var show=CFGX||c.length<=3?c:c.slice(0,2);show.forEach(function(x){var li=document.createElement('li');li.textContent=x;ul.appendChild(li)});
  if(c.length>3){var mb=document.createElement('button');mb.type='button';mb.className='cfg-m';mb.textContent=CFGX?'أقل':'+'+(c.length-2);mb.setAttribute('aria-expanded',CFGX?'true':'false');mb.setAttribute('aria-label',CFGX?'أخفِ بقية اختياراتك':'اعرض كل اختياراتك ('+c.length+')');mb.addEventListener('click',function(){CFGX=!CFGX;cfgSync();var b2=document.querySelector('.cfg-m');if(b2)b2.focus({preventScroll:true});var u2=document.querySelector('.cfg-c');if(u2)u2.scrollTop=0});var li2=document.createElement('li');li2.className='mli';li2.appendChild(mb);ul.appendChild(li2)}}
 var msg=(pkg&&(CUR==='s-info'||CUR==='s-files')?'السلام عليكم، عندي سؤال عن طلبي من موقع طاء: '+PK[pkg].t+'.':'السلام عليكم، أحتاج مساعدة في اختيار باقتي من موقع طاء.')+(c.length?'\nاختياري حتى الآن: '+c.join('، '):'');
 var h=$('cfg-h');h.href='https://wa.me/966573763445?text='+encodeURIComponent(msg);h.setAttribute('aria-label','تحتاج مساعدة في الاختيار؟ كلّم فريق العناية بالعملاء على واتساب')};
var CMP={str:{t:'قارن باقات العظم',s:'ما يختلف بين الباقات. والسعر يصلك بعد مراجعة مخططاتك.',cols:[['p1','<span class="lg">الباقة </span>الأولى','التنفيذ والإدارة'],['p2','<span class="lg">الباقة </span>الثانية','التنفيذ والتوريد والإدارة'],['p3','<span class="lg">الباقة </span>الثالثة','تجهيز الأرض والتنفيذ والتوريد والإدارة']],
  rows:[['حصر كميات كل مرحلة قبل بدئها لتشتري المواد بنفسك','100'],['توريد المواد: حديد سابك، والخرسانة الجاهزة، والطابوق','011'],['إسناد جوانب الحفر','011','aj'],['ماء الموقع وكهرباؤه والحراسة','011'],['الحفر والإحلال والدفان داخل المبنى وحول القواعد','001'],['دفان الحوش','001']],
  common:'الهيكل الخرساني كاملاً، والطابوق المعزول للجدران الخارجية وطابوق الجدران الداخلية، والسور الدائم والوارش وسترة السطح، وسباكة وكهرباء العظم، والمسامير والشنبر والفواصل وسلك الربط، والسور المؤقت ولوحة المشروع، وكاميرا للموقع، واعتماد الاستشاري والتأمين قبل كل صبة، وضمان 10 سنوات حسب كود البناء السعودي.'},
 fin:{t:'قارن باقات التشطيب',s:'كل باقة تشمل ما في التي قبلها وتضيف عليها.',cols:[['f1','الأساسية'],['f2','المتقدمة'],['f3','المتميزة'],['f4','الفاخرة'],['f5','الشاملة']],
  rows:[['مواد البلاط الداخلي والدرج','01111'],['الأبواب الداخلية','01111'],['النوافذ','01111'],['ماء الموقع وكهرباؤه','01111'],['مواد البلاط الخارجي','00111'],['الأبواب الخارجية والبوابات','00111'],['المطابخ','00011'],['أنظمة التيار الخفيف','00011'],['التجهيزات الداخلية','00011'],['الأعمال الخارجية','00011'],['المصعد','00001'],['أعمال الديكور','00001'],['المسبح إن وُجد في المخططات','00001']],
  common:'الكهرباء والسباكة واللياسة والدهان والجبس والعزل بالمواد، وتركيب البلاط مع مواد التسوية. التكييف غير مشمول ويُضاف عند الطلب.'}};
var CMPBACK=null;
function openCmp(k,from){var d=CMP[k],rec=k==='str'&&FITV?FITV.rec:null,tb=$('cmpd-tb');CMPBACK=from;$('cmpd-t').textContent=d.t;$('cmpd-s').textContent=d.s;
 var hc=function(i){return d.cols[i][0]===rec?' class="hl"':''};
 var h='<thead><tr><th scope="col"><span class="sr">البند</span></th>'+d.cols.map(function(c,i){return '<th scope="col"'+hc(i)+'>'+c[1]+(c[0]===rec?'<small>نقترحها لك</small>':'')+'</th>'}).join('')+'</tr></thead><tbody>';
 h+=d.rows.filter(function(r){return r[2]!=='aj'||AJ}).map(function(r){return '<tr><th scope="row">'+r[0]+'</th>'+r[1].split('').map(function(v,i){return '<td'+hc(i)+'>'+(v==='1'?'<span class="y" aria-label="مشمول">✓</span>':'<span class="n" aria-label="غير مشمول">—</span>')+'</td>'}).join('')+'</tr>'}).join('');
 h+='</tbody><tfoot><tr><td></td>'+d.cols.map(function(c,i){return '<td'+hc(i)+'><button type="button" data-cp="'+c[0]+'" aria-label="اختر '+(c[2]||'الباقة '+c[1])+'">اختر</button></td>'}).join('')+'</tr></tfoot>';
 tb.innerHTML=h;$('cmpd-c').innerHTML='<b>'+(k==='str'?'وفي الباقات الثلاث: ':'وفي الباقات الخمس: ')+'</b>'+d.common;
 [].slice.call(tb.querySelectorAll('[data-cp]')).forEach(function(bt){bt.addEventListener('click',function(){CMPBACK=null;$('cmpd').close();pick(bt.dataset.cp)})});
 var dl=$('cmpd');if(dl.showModal)dl.showModal();else dl.setAttribute('open','')}
document.querySelectorAll('[data-cmp]').forEach(function(b){b.addEventListener('click',function(){openCmp(b.dataset.cmp,b)})});
$('cmpd-x').addEventListener('click',function(){$('cmpd').close()});
$('cmpd').addEventListener('click',function(e){if(e.target===this)this.close()});
$('cmpd').addEventListener('close',function(){if(CMPBACK)CMPBACK.focus();CMPBACK=null});
show('s-use');hist=['s-use'];
})();
"""

PAGES = [
    ("index.html", "مؤسسة طاء الرائدة للمقاولات العامة", home, True),
    ("services-structure.html", "أعمال العظم | مؤسسة طاء الرائدة", structure, True),
    ("services-finishing.html", "أعمال التشطيبات | مؤسسة طاء الرائدة", finishing, True),
    ("projects.html", "مشاريعنا | مؤسسة طاء الرائدة", projects, True),
    ("project.html", "فيلا سكنية — الظهران | مؤسسة طاء الرائدة", project, True),
    ("about.html", "عن المؤسسة | مؤسسة طاء الرائدة", about, True),
    ("join.html", "اعمل معنا | مؤسسة طاء الرائدة", join, False),
    ("contact.html", "تواصل معنا | مؤسسة طاء الرائدة", contact, False),
    ("price.html", "اطلب عرض سعر | مؤسسة طاء الرائدة", price, False),
    ("privacy.html", "الخصوصية | مؤسسة طاء الرائدة", privacy, False),
]
DESC = "مؤسسة طاء الرائدة للمقاولات العامة — أعمال العظم والتشطيبات للفلل والمباني السكنية في المنطقة الشرقية."

def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path) or OUT, exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write(text)

if not LIVE:
    for f, t, b, hero in PAGES:
        cur = f if f in dict(NAV) else ("projects.html" if f == "project.html" else None)
        write(f, page(f, t, DESC, b, hero, cur, PRICE_JS if f == "price.html" else ""))
    print("built", len(PAGES))
else:
    # the quote tool stays the hand-kept price/index.html; projects wait for real projects
    built = []
    for f, t, b, hero in PAGES:
        if f in ("projects.html", "project.html", "price.html"): continue
        rel = URL[f].strip("/")
        write(os.path.join(rel, "index.html") if rel else "index.html", live(page(f, t, DESC, b, hero, f if f in dict(NAV) else None)))
        built.append(URL[f])
    lost = f"""<section class="lost"><div class="wrap"><p class="eyebrow">404</p><h1>هذه الصفحة غير موجودة.</h1>
<p>ربما تغيّر عنوانها أو كُتب الرابط خطأً.</p><div class="btns"><a class="btn red" href="index.html">الصفحة الرئيسية</a><a class="btn ghost" href="price.html">اطلب عرض سعر</a></div></div></section>"""
    write("404.html", live(page("404.html", "الصفحة غير موجودة | مؤسسة طاء الرائدة", DESC, lost, False)))
    urls = built + ["/price/", "/store/"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", "User-agent: *\nDisallow: /d/\nDisallow: /f/\nDisallow: /q/\nDisallow: /t/\nDisallow: /a/\n\nSitemap: "
          + SITE + "/sitemap.xml\n")
    # one menu and footer everywhere: stamp them into the hand-kept quote tool and store
    for rel, cur in (("price/index.html", None), ("store/index.html", "/store/")):
        path = os.path.join(OUT, rel)
        s = open(path, encoding="utf-8").read()
        s2 = re.sub(r'<nav class="nav" id="nav" aria-label="القائمة الرئيسية">.*?</nav>',
                    lambda m: live(f'<nav class="nav" id="nav" aria-label="القائمة الرئيسية">{nav_html(cur)}</nav>'), s, count=1, flags=re.S)
        s2 = re.sub(r"<footer>.*?</footer>", lambda m: live(FOOTER), s2, count=1, flags=re.S)
        canon = f'<link rel="canonical" href="{SITE}/{rel[:-len("index.html")]}">'
        if canon not in s2: s2 = s2.replace("<title>", canon + "\n<title>", 1)
        assert s2.count("<footer>") == 1 and "/#partners" not in s2, rel
        write(rel, s2)
    print("built live", len(built), "pages + 404, sitemap, robots; menu and footer stamped into price/ and store/")
