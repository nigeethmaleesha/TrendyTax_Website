"""Build pre-rendered static pages: python build_pages.py (not needed to deploy)."""
from pathlib import Path
from html import escape
from service_pricing_content import DETAILS, DETAIL_MAP, ORIGINAL_SLUGS, service_path, render_service, render_pricing
root=Path(__file__).parent
arrow='<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14m-7-7 7 7-7 7"/></svg>'
diag='<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M7 7h10v10"/></svg>'
# Direct photographs hosted by Unsplash; photographer credit links collected in IMAGE-SOURCES.md.
photos={
 'hero':'https://images.unsplash.com/photo-1497366811353-6870744d04b2?auto=format&fit=crop&w=1200&q=85',
 'workspace':'https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1250&q=85',
 'collab':'https://images.unsplash.com/photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=1250&q=82',
 'desk':'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?auto=format&fit=crop&w=1100&q=82',
 'architecture':'https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1100&q=82',
 'office':'https://images.unsplash.com/photo-1497366858526-0766cadbe8fa?auto=format&fit=crop&w=1100&q=82',
}
def image(url,alt='',loading='lazy',cls=''):
 return f'<img src="{escape(url,quote=True)}" alt="{escape(alt,quote=True)}" loading="{loading}" decoding="async" class="{cls}">'
def brand(prefix='',footer=False):
 # Official multicolour symbol is client-provided; historical masthead has navy serif wordmark.
 return f'<a class="brand" href="{prefix}index.html" aria-label="Trendy Tax Solutions — Home">{image(prefix+"assets/img/brand-mark.png", "", "eager" if not footer else "lazy", "brand-symbol")}<span class="brand-copy">TRENDY TAX SOLUTIONS</span></a>'
def header(active='',prefix=''):
 nav=[('Home','index.html'),('About Us','about.html'),('Services','services.html'),('Pricing','pricing.html'),('Achievements','achievements.html'),('Insights','insights.html'),('Contact','contact.html')]
 links=[]
 for label,href in nav:
  current=active==href
  if href=='services.html':
   service_active=current or active.startswith('service-')
   sublinks=''.join(f'<a href="{prefix}{service_path(slug)}"'+(' aria-current="page"' if active==service_path(slug) else '')+f'>{escape(name)}</a>' for slug,name,_,_,_ in DETAILS)
   overview=f'<a href="{prefix}services.html"'+(' aria-current="page"' if current else '')+'>All Services</a>'
   links.append(f'<div class="service-nav"><a href="{prefix}services.html" class="{"active" if service_active else ""}"'+(' aria-current="page"' if current else '')+f'>Services</a><details class="service-nav-disclosure"><summary aria-label="Toggle service pages"><span aria-hidden="true">⌄</span></summary><div class="service-nav-menu">{overview}{sublinks}</div></details></div>')
  else:
   links.append(f'<a href="{prefix}{href}" class="{"active" if current else ""}"'+(' aria-current="page"' if current else '')+f'>{label}</a>')
 links=''.join(links)
 return f'''<a href="#main" class="skip">Skip To Content</a><header class="header" id="site-header"><div class="shell header-inner">
 {brand(prefix)}
 <button class="menu-toggle" type="button" aria-label="Open Navigation" aria-controls="primary-nav" aria-expanded="false"><span></span></button>
 <nav class="nav" id="primary-nav" aria-label="Main Navigation">{links}<a class="nav-cta" href="{prefix}contact.html">Get In Touch {diag}</a></nav></div></header>'''
def footer(prefix=''):
 return f'''<footer class="footer"><div class="shell footer-top"><div>{brand(prefix,True)}<p class="footer-about">Straightforward accounting, tax and business advice from Hobart, Tasmania.</p></div>
 <div><h4>Explore</h4><div class="footer-links"><a href="{prefix}about.html">About Us</a><a href="{prefix}services.html">Services</a><a href="{prefix}pricing.html">Pricing</a><a href="{prefix}achievements.html">Achievements</a><a href="{prefix}insights.html">Insights</a><a href="{prefix}contact.html">Contact</a></div></div>
 <div><h4>Contact</h4><div class="footer-links"><a href="tel:1300968554">1300 968 554</a><a href="mailto:info@trendytaxsolutions.com.au">Email Our Team</a><span class="footer-text">162 Macquarie Street<br>Hobart TAS 7000</span><a href="https://www.trendytaxsolutions.com.au/book-online" target="_blank" rel="noopener noreferrer">Book A Consultation ↗</a></div></div>
 <div><h4>Subscribe to our newsletter</h4><p class="footer-text">Receive occasional accounting, tax and business insights from our Hobart team.</p><form class="subscribe" id="newsletter-form"><label class="sr-only" for="newsletter-email">Your Email Address</label><input id="newsletter-email" type="email" name="email" placeholder="Email Address" required autocomplete="email"><button type="submit">Subscribe</button></form><div class="subscribe-feedback" id="newsletter-feedback" role="status" aria-live="polite"></div><p class="footer-text" style="font-size:10px">Opens an email draft. No subscription is stored on this preview.</p></div></div>
 <div class="shell footer-bottom"><span>© <span data-year>2026</span> Trendy Tax Solutions. All Rights Reserved.</span><span><a href="{prefix}privacy.html">Privacy Information</a> &nbsp; · &nbsp; Hobart, Tasmania</span></div></footer>'''
def doc(title,description,body,active='',prefix='',ogimage=None):
 return f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#183143"><meta name="description" content="{escape(description,quote=True)}"><meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:type" content="website"><link rel="icon" href="{prefix}assets/img/brand-mark.png" type="image/png"><link rel="stylesheet" href="{prefix}assets/css/style.css"><link rel="stylesheet" href="{prefix}assets/css/services-pricing.css"><title>{escape(title)}</title><link rel="stylesheet" href="{prefix}assets/css/chatbot.css"></head><body>{header(active,prefix)}<main id="main">{body}</main>{footer(prefix)}<script src="{prefix}assets/js/main.js" defer></script><script defer src="{prefix}assets/js/chatbot.js" data-chat-theme="classic"></script></body></html>'''
def heading(eyebrow,title,description=None):
 return f'<div class="page-hero"><div class="shell"><div><span class="eyebrow">{eyebrow}</span><h1>{title}</h1></div><p>{description or ""}</p></div></div>'
def cta(prefix=''):
 return f'''<section class="cta-band"><div class="shell"><div><span class="eyebrow on-dark">Let's Start A Conversation</span><h2>Good Decisions Start With Clarity.</h2></div><a href="{prefix}contact.html" class="btn btn-light">Speak With Our Team {diag}</a></div></section>'''
def service(label,desc,n,href='contact.html'):
 return f'''<a class="service-card reveal" href="{href}"><h3>{label}</h3><p>{desc}</p><span class="service-arrow">{diag}</span></a>'''
def article_card(cat,title,url,img,alt):
 return f'''<a class="insight-card reveal" href="{url}" data-category="{cat.lower()}"><div class="insight-img">{image(img,alt)}</div><div class="insight-body"><span class="insight-meta">{cat} · 4 Min Read</span><h3>{title}</h3><span class="text-link">Read Article {diag}</span></div></a>'''
services=[
 ('Tax & Compliance','Tax returns, BAS, GST and clear assistance with your reporting obligations.'),
 ('Business Advisory','Practical guidance on business decisions, structure and long-term goals.'),
 ('Bookkeeping','Accurate, up-to-date records so you can focus on running your business.'),
 ('Payroll & Super','Payroll processes, superannuation administration and STP support.'),
 ('Business Plans','Planning support for new ventures and established operations.'),
 ('SMSF Administration','Financial statements and tax-return preparation for self-managed super funds.'),
 ('Virtual CFO','Financial insight and ongoing guidance for growing businesses.'),
 ('Budgeting & Cash Flow','Clearer forecasting, budgets and cash-flow management.'),
 ('Individual Tax Returns','Tax-return preparation and support for individuals.'),
]
articles=[
 ('Business','Three Habits For A Healthier Business Cash Flow','insights/cash-flow.html',photos['desk'],'Notebook and financial paperwork on a desk'),
 ('Bookkeeping','A Simpler Routine For Staying On Top Of Your Books','insights/bookkeeping.html',photos['workspace'],'Bright workspace with desks and windows'),
 ('Tax','Preparing Your Records Before Tax Time','insights/tax-readiness.html',photos['architecture'],'Modern office towers against a bright sky'),
]
# HOME
home=f'''<section class="hero"><div class="shell"><div class="hero-content reveal"><span class="eyebrow">Accounting & Tax Advisory · Hobart</span><h1>Clear Numbers.<br><em>Confident Decisions.</em></h1><p class="lead">Practical tax, accounting and business advice that helps you move forward with confidence.</p><div class="hero-actions"><a class="btn btn-primary" href="services.html">Explore Our Services {diag}</a><a class="btn btn-outline" href="contact.html">Let's Talk {arrow}</a></div><div class="hero-note"><span></span>Professional. Personal. Straightforward.</div></div><div class="hero-image reveal delay1"><div class="image-frame">{image(photos['hero'],'Naturally lit contemporary office with meeting chairs', 'eager')}</div><div class="hero-caption"><strong>Based In Hobart, Tasmania</strong>Thoughtful advice for business owners and individuals.</div></div></div></section>
<div class="trustbar"><div class="shell"><span class="trust-item"><i></i>Tax & Compliance</span><span class="trust-item"><i></i>Accounting & Bookkeeping</span><span class="trust-item"><i></i>Business Advisory</span><span class="trust-item"><i></i>Hobart, Australia</span></div></div>
<section class="home-video-section" id="hobart-video" aria-label="Hobart waterfront film">
 <div class="home-video-frame home-video-frame--solo" data-hobart-video>
  <video class="home-video-motion" autoplay muted loop playsinline webkit-playsinline preload="auto" disablepictureinpicture disableremoteplayback controlslist="nodownload nofullscreen noremoteplayback" poster="assets/img/hobart-video-preview.webp" tabindex="-1" aria-hidden="true">
   <source src="assets/video/hobart-loop.mp4" type="video/mp4">
  </video>
 </div>
</section>
<section class="section credentials-section" id="our-credentials"><div class="shell">
 <div class="section-head reveal"><div><span class="eyebrow">Professional Credentials &amp; Partnerships</span><h2>Our Professional Connections.</h2></div><p class="body-copy">A selection of credentials and professional marks supplied by Trendy Tax Solutions.</p></div>
 <div class="credentials-grid">
  <div class="credential-card reveal">{image('assets/img/credentials/caanz.png','Chartered Accountants Australia and New Zealand')}<span>CA ANZ</span></div>
  <div class="credential-card reveal">{image('assets/img/credentials/registered-tax-agent.png','Registered Tax Agent')}<span>Registered Tax Agent</span></div>
  <div class="credential-card reveal">{image('assets/img/credentials/asic-agent.jpg','ASIC Registered Agent')}<span>ASIC Registered Agent</span></div>
  <div class="credential-card reveal">{image('assets/img/credentials/tax-institute.jpg','The Tax Institute Chartered Tax Adviser')}<span>The Tax Institute</span></div>
  <div class="credential-card reveal">{image('assets/img/credentials/xfactor-xero-silver.jpg','Xero Silver Partner')}<span>Xero Silver Partner</span></div>
  <div class="credential-card reveal">{image('assets/img/credentials/mfaa-member.jpg','Mortgage and Finance Association of Australia Member')}<span>MFAA</span></div>
 </div>
 <div class="credentials-cta reveal"><div><span class="eyebrow">The People Behind The Practice</span><h3>More Than The Numbers.</h3><p>Discover the people and approach behind Trendy Tax Solutions.</p></div><a href="about.html" class="btn btn-primary">About Us {diag}</a></div>
 </div></section>
<section class="section"><div class="shell"><div class="section-head reveal"><div><span class="eyebrow">What We Do</span><h2>Essential Support, Without The Complexity.</h2></div><a class="text-link" href="services.html">View All Services {diag}</a></div><div class="grid3 home-services">{''.join(service(services[i][0],services[i][1],i+1,service_path(ORIGINAL_SLUGS[i])) for i in [0,1,2])}</div></div></section>
<section class="section alt"><div class="shell story-grid"><div class="story-image reveal"><div class="image-frame">{image(photos['workspace'],'Light-filled modern office work area')}</div></div><div class="story-copy reveal delay1"><span class="eyebrow">A Better Way To Work</span><h2>Advice That Makes Sense For You.</h2><p class="body-copy">Your finances shouldn't be harder to understand than they need to be. We combine careful attention to detail with clear, useful conversations.</p><div class="steps"><div class="step"><b>01</b><div><strong>Understand Your Goals</strong><p>We begin by listening to what matters to you.</p></div></div><div class="step"><b>02</b><div><strong>Keep Things Clear</strong><p>We explain the numbers and your options simply.</p></div></div><div class="step"><b>03</b><div><strong>Plan The Next Move</strong><p>We help you make informed decisions.</p></div></div></div><a href="about.html" class="text-link">Discover Our Approach {diag}</a></div></div></section>
<section class="section"><div class="shell team-grid"><div class="team-copy reveal"><span class="eyebrow">The People Behind The Work</span><h2>Professional Expertise. A Personal Approach.</h2><p class="body-copy">Good advice starts with a conversation. Our approach is grounded in trust, attention and practical support.</p><a href="about.html" class="btn btn-outline">About Our Firm {arrow}</a></div><div class="team-visual reveal delay1">{image('assets/img/team-portrait.jpg','Professional team portrait supplied by Trendy Tax Solutions')}</div></div></section>
<section class="section alt"><div class="shell"><div class="section-head reveal"><div><span class="eyebrow">Insights</span><h2>Useful Thinking, Simply Shared.</h2></div><a class="text-link" href="insights.html">All Insights {diag}</a></div><div class="grid2">{article_card(*articles[0])}{article_card(*articles[1])}</div></div></section>{cta()}'''
(root/'index.html').write_text(doc('Trendy Tax Solutions | Accounting & Tax Advisory In Hobart','Straightforward accounting, tax and business advisory services in Hobart, Tasmania.',home,'index.html'),encoding='utf-8')
# ABOUT
# Client-supplied photographs for the About Us slideshow (kept locally, in full).
about_gallery_photos = [
 ("assets/img/about-gallery/panel-discussion.jpg", "A professional panel discussion with speakers and an audience", "Panel Discussion"),
 ("assets/img/about-gallery/chartered-accountants-address.jpg", "An accountant speaking at a lectern at a Chartered Accountants event", "Professional Address"),
 ("assets/img/about-gallery/chartered-accountants-presentation.jpg", "Side view of a speaker presenting at a Chartered Accountants event", "Speaking Engagement"),
 ("assets/img/about-gallery/mentor-of-the-year.jpg", "Mentor of the Year award winner receiving recognition on stage", "Mentor Of The Year"),
 ("assets/img/about-gallery/australian-accounting-awards.jpg", "Accountant holding an award at the Australian Accounting Awards", "Australian Accounting Awards"),
 ]

def make_gallery():
 slides=[]
 thumbs=[]
 dimensions=[(1600,1200),(1067,1600),(1600,1067),(1600,1066),(1600,1066)]
 for i,(src,alt,title) in enumerate(about_gallery_photos):
  selected = i == 0
  slides.append(
   f'<figure class="about-gallery-slide{" is-active" if selected else ""}" role="group" aria-roledescription="slide" aria-label="Photo {i+1} of {len(about_gallery_photos)}: {title}" aria-hidden="{"false" if selected else "true"}" data-gallery-title="{title}">'
   f'<div class="about-gallery-photo" style="--gallery-photo:url(\'{src}\')"><img src="{src}" alt="{alt}" loading="{"eager" if selected else "lazy"}" decoding="async" width="{dimensions[i][0]}" height="{dimensions[i][1]}"></div></figure>'
  )
  thumbs.append(
   f'<button type="button" class="about-gallery-thumb{" is-current" if selected else ""}" data-gallery-to="{i}" aria-controls="about-gallery-stage" aria-label="Show image: {title}" aria-pressed="{"true" if selected else "false"}">'
   f'<span class="about-gallery-thumb-photo"><img src="{src}" alt="" loading="lazy" decoding="async"></span>'
   f'<span class="about-gallery-thumb-title">{title}</span></button>'
  )
 prev_svg = '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
 next_svg = '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>'
 pause_svg = '<svg class="about-gallery-pause-icon" aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M9 5v14M15 5v14"/></svg>'
 play_svg = '<svg class="about-gallery-play-icon" aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m8 5 11 7-11 7z"/></svg>'
 return (
  '<section class="section alt" id="about-gallery"><div class="shell"><div class="section-head reveal"><div><span class="eyebrow">Our Gallery</span><h2>A Look At Our World.</h2></div><p class="body-copy">Moments from professional events, presentations and awards.</p></div>'
  '<div class="about-gallery reveal" data-about-gallery role="region" aria-roledescription="carousel" aria-label="Professional events and awards photo gallery">'
  '<div class="about-gallery-layout"><div class="about-gallery-main">'
  '<div class="about-gallery-stage" id="about-gallery-stage">' + ''.join(slides) + '</div>'
  '<div class="about-gallery-footer"><div class="about-gallery-meta" aria-live="off" aria-atomic="true"><span class="about-gallery-label" data-gallery-label>Panel Discussion</span></div>'
  '<div class="about-gallery-nav"><button type="button" data-gallery-toggle data-paused="false" aria-label="Pause automatic slideshow" aria-pressed="false">' + pause_svg + play_svg + '</button>'
  '<button type="button" data-gallery-prev aria-controls="about-gallery-stage" aria-label="Previous photo">' + prev_svg + '</button><button type="button" data-gallery-next aria-controls="about-gallery-stage" aria-label="Next photo">' + next_svg + '</button></div></div>'
  '<div class="about-gallery-progress" aria-hidden="true"><span data-gallery-progress></span></div></div>'
  '<div class="about-gallery-rail"><div class="about-gallery-rail-heading"><span>Gallery Highlights</span></div>' + ''.join(thumbs) + '</div></div></div></div></section>'
 )

gallery_markup = make_gallery()
team_markup = '<section class="section tts-team-founder" id="founder-profile" aria-labelledby="founder-profile-title">\n  <div class="shell">\n    <div class="section-head"><div><span class="eyebrow">Our Leadership</span><h2 id="founder-profile-title">Meet Our Founder &amp; Managing Director.</h2></div></div>\n    <div class="tts-founder-profile">\n      <div class="tts-founder-identity">\n        <div class="tts-founder-photo"><img src="assets/img/team/sam-naragala.webp" alt="Sam Naragala" width="1200" height="800" loading="lazy" decoding="async"></div>\n        <h3>Sam Naragala</h3>\n        <p class="tts-team-role">Founder &amp; Managing Director</p>\n      </div>\n      <div class="tts-founder-bio tts-full-bio">\n        <p class="tts-founder-intro">Sam Naragala is an award-winning finance professional, entrepreneur and trusted adviser with more than a decade of experience across accounting, taxation, strategic business advisory and financial services.</p>\n        <div class="tts-profile-block"><h4>Professional Qualifications &amp; Client Advisory</h4><p>As a Chartered Accountant (CA), Chartered Tax Adviser (CTA), Registered Tax Agent and qualified Finance and Mortgage Broker, Sam supports individuals, entrepreneurs and established businesses across a diverse range of industries. He is known for bringing clarity to complex financial and taxation matters, identifying meaningful opportunities for growth, and helping clients build strategies for sustainable, long-term wealth creation.</p></div>\n        <div class="tts-profile-block"><h4>Awards &amp; Recognition</h4><p>Sam’s contribution to the profession has been recognised nationally. In 2025, he was named Young Chartered Accountant of the Year (Tasmania) by Chartered Accountants Australia and New Zealand (CA ANZ) and received the Mentor of the Year award at the Australian Accounting Awards, recognitions that reflect both his professional expertise and his generous commitment to developing others.</p></div>\n        <div class="tts-profile-block"><h4>Professional Leadership</h4><p>Beyond his professional practice, Sam actively contributes to the advancement of the accounting profession. He serves as a Regional Councillor for Chartered Accountants Australia and New Zealand (CA ANZ) and as a member of La Trobe University&#x27;s Bachelor and Master of Accounting Course Advisory Committee, helping strengthen the connection between education, industry and the next generation of finance professionals.</p></div>\n        <div class="tts-profile-block"><h4>Business Experience &amp; Advisory Philosophy</h4><p>As a business owner and entrepreneur himself, Sam understands the ambition, discipline and commercial judgement required to build and sustain a successful business. This firsthand experience shapes his advisory philosophy, combining technical expertise with practical business insight and a genuine understanding of his clients&#x27; aspirations.</p></div>\n        <div class="tts-profile-block"><h4>Commitment to Clients</h4><p>For Sam, the true measure of professional excellence lies not merely in the quality of advice delivered, but in the enduring value it creates, the confidence it inspires and the opportunities it unlocks.</p></div>\n      </div>\n    </div>\n  </div>\n</section>\n<section class="section tts-team-section" id="our-team" aria-labelledby="our-team-title">\n  <div class="shell">\n    <div class="section-head"><div><span class="eyebrow">Our People</span><h2 id="our-team-title">Meet Our Team.</h2></div></div>\n    <div class="tts-profile-list">\n      <article class="tts-person-profile" aria-labelledby="hari-shahi-name">\n        <div class="tts-person-identity">\n          <div class="tts-person-photo"><img src="assets/img/team/hari-shahi.webp" alt="Hari Shahi" width="432" height="432" loading="lazy" decoding="async"></div>\n          <h3 id="hari-shahi-name">Hari Shahi</h3>\n          <p class="tts-team-role">Tax Manager</p>\n        </div>\n        <div class="tts-person-bio tts-full-bio">\n        <p class="tts-person-intro">Hari is a qualified Chartered Accountant and Registered Tax Agent with over seven years of experience in taxation and business advisory services, including working with leading mid-tier accounting firms in Sydney and Hobart.</p>\n        <div class="tts-profile-block"><h4>Areas of Expertise</h4><p>He specialises in individual and business taxation, company and trust compliance, self-managed superannuation funds (SMSFs), and business restructuring.</p></div>\n        <div class="tts-profile-block"><h4>Client Commitment</h4><p>Hari is committed to providing practical, tailored taxation solutions that help clients achieve their financial goals.</p></div>\n        </div>\n      </article>\n      <article class="tts-person-profile" aria-labelledby="katy-hizon-name">\n        <div class="tts-person-identity">\n          <div class="tts-person-photo"><img src="assets/img/team/katy-hizon.webp" alt="Katy Hizon" width="444" height="444" loading="lazy" decoding="async"></div>\n          <h3 id="katy-hizon-name">Katy Hizon</h3>\n          <p class="tts-team-role">Payroll Manager</p>\n        </div>\n        <div class="tts-person-bio tts-full-bio">\n        <p class="tts-person-intro">Katy is an experienced payroll professional with over eight years of experience in Australian payroll management.</p>\n        <div class="tts-profile-block"><h4>Qualifications &amp; Membership</h4><p>She holds a Master of Professional Accounting and is a member of the Institute of Public Accountants (IPA).</p></div>\n        <div class="tts-profile-block"><h4>Payroll Expertise</h4><p>With extensive knowledge of payroll compliance, superannuation and employment-related obligations, Katy assists our clients in managing their payroll processes accurately and efficiently.</p></div>\n        <div class="tts-profile-block"><h4>Client Commitment</h4><p>She is committed to delivering reliable, timely and practical payroll solutions, allowing business owners to focus on growing their businesses.</p></div>\n        </div>\n      </article>\n      <article class="tts-person-profile" aria-labelledby="janithri-perera-name">\n        <div class="tts-person-identity">\n          <div class="tts-person-photo"><img src="assets/img/team/janithri-perera.webp" alt="Janithri Perera" width="493" height="523" loading="lazy" decoding="async"></div>\n          <h3 id="janithri-perera-name">Janithri Perera</h3>\n          <p class="tts-team-role">Accountant</p>\n        </div>\n        <div class="tts-person-bio tts-full-bio">\n        <p class="tts-person-intro">Janithri graduated from Rajarata University of Sri Lanka with a Bachelor of Science (Honours) in Accountancy and Finance and joined Trendy Tax Solutions as a Graduate Accountant in September 2025.</p>\n        <div class="tts-profile-block"><h4>Professional Interests</h4><p>With a keen interest in accounting and taxation, she values accuracy, attention to detail and continuous learning.</p></div>\n        <div class="tts-profile-block"><h4>Professional Development</h4><p>Janithri is committed to expanding her professional knowledge, strengthening her skills and contributing positively to the team.</p></div>\n        </div>\n      </article>\n      <article class="tts-person-profile" aria-labelledby="yogesh-shahi-name">\n        <div class="tts-person-identity">\n          <div class="tts-person-photo"><img src="assets/img/team/yogesh-shahi.webp" alt="Yogesh Shahi" width="673" height="720" loading="lazy" decoding="async"></div>\n          <h3 id="yogesh-shahi-name">Yogesh Shahi</h3>\n          <p class="tts-team-role">Graduate Accountant</p>\n        </div>\n        <div class="tts-person-bio tts-full-bio">\n        <p class="tts-person-intro">Yogesh studied at Charles Darwin University and joined Trendy Tax Solutions in 2026.</p>\n        <div class="tts-profile-block"><h4>Learning &amp; Practical Experience</h4><p>He is passionate about continuous learning, gaining practical experience and applying his knowledge to real-world situations.</p></div>\n        <div class="tts-profile-block"><h4>Professional Development</h4><p>Yogesh enjoys embracing new challenges and is committed to continually developing his skills and growing both personally and professionally.</p></div>\n        </div>\n      </article>\n    </div>\n  </div>\n</section>\n'
about=f'''<section class="section page-start about-founder-section"><div class="shell"><h1 class="sr-only">About Us</h1>
 <div class="about-founder-layout">
  <div class="about-founder-copy reveal"><span class="eyebrow">About Us · Our Founder</span><h2>Professional Expertise.<br>A Personal Approach.</h2>
  <p class="body-copy">Trendy Tax Solutions is a Hobart-based accounting practice supporting individuals and businesses with accounting, taxation and business advice.</p>
  <p class="body-copy">We believe reliable, responsive support and a genuine understanding of your needs make all the difference. Our approach is built around approachable conversations, lasting relationships and clear, practical advice.</p>
  <a href="contact.html" class="text-link">Get In Touch {diag}</a></div>
  <div class="about-founder-casual reveal delay1"><div class="about-founder-casual-frame">{image('assets/img/founder-seated.png','Founder of Trendy Tax Solutions seated in casual clothing and glasses')}</div><span class="about-photo-label">Meet The Founder</span></div>
 </div>
 <figure class="about-founder-formal reveal"><div class="about-founder-formal-frame">{image('assets/img/founder-office.png','Founder of Trendy Tax Solutions seated at a desk in formal business attire')}</div><figcaption><span>Our Founder</span><span>Trendy Tax Solutions · Hobart</span></figcaption></figure>
 <div class="about-achievements-cta reveal"><div><span class="eyebrow">Our Story In Action</span><h3>Explore Our Milestones &amp; Recognition.</h3></div><a href="achievements.html" class="btn btn-outline">See Our Achievements {diag}</a></div>
 </div></section>
{team_markup}<section class="section alt"><div class="shell"><div class="section-head reveal"><div><span class="eyebrow">Our Direction</span><h2>Built On Clarity And Trust.</h2></div></div><div class="statements"><div class="statement reveal"><span class="num">Vision</span><h3>Our Vision</h3><p>To be a respected accounting practice known for professionalism, reliability and practical solutions.</p></div><div class="statement reveal delay1"><span class="num">Mission</span><h3>Our Mission</h3><p>To provide quality support through thoughtful accounting, tax and bookkeeping services.</p></div><div class="statement reveal delay2"><span class="num">Approach</span><h3>Our Approach</h3><p>Listen closely, explain clearly and help clients make decisions with confidence.</p></div></div></div></section>
<section class="section"><div class="shell"><div class="section-head reveal"><div><span class="eyebrow">What Matters To Us</span><h2>Values That Guide Our Work.</h2></div></div><div class="values"><div class="value"><h3>Professionalism</h3><p>Care in every detail.</p></div><div class="value"><h3>Care</h3><p>People come first.</p></div><div class="value"><h3>Connection</h3><p>Relationships built to last.</p></div><div class="value"><h3>Respect</h3><p>Advice you can trust.</p></div><div class="value"><h3>Curiosity</h3><p>Ideas that move forward.</p></div></div></div></section>
{gallery_markup}{cta()}'''
about_html = doc('About Us | Trendy Tax Solutions','Learn about our practical, personal approach to tax, accounting and business advice in Hobart.',about,'about.html')
# Only About Us loads slideshow styling/behaviour. Other pages stay unchanged.
about_html = about_html.replace('<title>About Us | Trendy Tax Solutions</title>', '<link rel="stylesheet" href="assets/css/about-gallery.css?v=3"><link rel="stylesheet" href="assets/css/about-team.css"><title>About Us | Trendy Tax Solutions</title>', 1)
about_html = about_html.replace('<script src="assets/js/main.js" defer></script>', '<script src="assets/js/main.js" defer></script><script src="assets/js/about-gallery.js?v=2" defer></script>', 1)
(root/'about.html').write_text(about_html,encoding='utf-8')

# ACHIEVEMENTS — evidence-driven recognition and event imagery supplied by client.
recognition_items = [
 ('award-young-ca-2025.jpg','Young Chartered Accountant of the Year','2025 · Tasmania winner'),
 ('award-mentor-2025.jpg','Mentor of the Year','Australian Accounting Awards · 2025 winner'),
 ('award-finalist-2024.jpg','Australian Accounting Awards','2024 finalist'),
 ('award-finalist-2025.jpg','Australian Accounting Awards','2025 finalist'),
 ('cyber-security-badge.jpg','Practice Protect','Cyber Security Best Practice'),
]
awards_cards=''.join(
 f'<article class="award-card reveal"><div class="award-card-art">{image("assets/img/credentials/"+filename,title+" "+subtitle)}</div><div class="award-card-copy"><h3>{title}</h3><p>{subtitle}</p></div></article>'
 for filename,title,subtitle in recognition_items
)
event_items=[
 ('assets/img/about-gallery/panel-discussion.jpg','Panel discussion'),
 ('assets/img/about-gallery/chartered-accountants-address.jpg','Professional address'),
 ('assets/img/about-gallery/chartered-accountants-presentation.jpg','Speaking engagement'),
 ('assets/img/about-gallery/mentor-of-the-year.jpg','Awards presentation'),
 ('assets/img/about-gallery/australian-accounting-awards.jpg','Australian Accounting Awards'),
]
event_cards=''.join(f'<figure class="achievement-event reveal{" achievement-event--portrait" if label == "Professional address" else ""}">{image(file,label)}<figcaption>{label}</figcaption></figure>' for file,label in event_items)
achievements=f'''<section class="section page-start achievements-hero"><div class="shell"><span class="eyebrow">Our Journey</span><h1>Our Achievements.</h1><p class="lead">Recognition, professional milestones and memorable moments from events and awards.</p></div></section>
<section class="section achievements-awards"><div class="shell"><div class="section-head reveal"><div><span class="eyebrow">Awards &amp; Recognition</span><h2>Moments Worth Celebrating.</h2></div><p class="body-copy">Recognition artwork and photographs provided by the Trendy Tax Solutions team.</p></div><div class="awards-grid">{awards_cards}</div></div></section>
<section class="section alt achievements-events"><div class="shell"><div class="section-head reveal"><div><span class="eyebrow">Professional Events</span><h2>Sharing, Learning &amp; Connecting.</h2></div><p class="body-copy">A selection of photographs from professional events, presentations and awards.</p></div><div class="achievement-events-grid">{event_cards}</div></div></section>
<section class="section achievements-community"><div class="shell"><div class="achievements-community-inner"><div><span class="eyebrow">Community &amp; Volunteer Work</span><h2>Giving Back Matters.</h2><p class="body-copy">We're preparing this space for the team's approved volunteering stories and community initiatives.</p></div><a href="contact.html" class="btn btn-outline">Connect With Us {diag}</a></div></div></section>
{cta()}'''
(root/'achievements.html').write_text(doc('Our Achievements | Trendy Tax Solutions','Awards, professional milestones and events at Trendy Tax Solutions.',achievements,'achievements.html'),encoding='utf-8')

# SERVICES
service_rows=[(name,desc,ORIGINAL_SLUGS[i]) for i,(name,desc) in enumerate(services)]
service_rows += [(DETAIL_MAP[slug][0],DETAIL_MAP[slug][1],slug) for slug in ('accounting','company-secretarial')]
srv=f'''<section class="section page-start"><div class="shell"><h1 class="sr-only">Services</h1><div class="section-head reveal"><div><span class="eyebrow">How We Can Help</span><h2>What We Do, At A Glance.</h2></div><p class="body-copy">Choose the service that fits what you need. Our team can help you understand your next step.</p></div><div class="services-list">{''.join(f'<a href="{service_path(slug)}" class="service-row reveal"><div><h3>{escape(name)}</h3><p>{escape(desc)}</p></div><span class="service-arrow">{diag}</span></a>' for name,desc,slug in service_rows)}</div><p class="service-list-footer">Not sure which service you need? <a href="contact.html">Tell Us About Your Enquiry</a>. <a href="pricing.html">View Pricing</a>.</p></div></section>
<section class="section alt"><div class="shell story-grid"><div class="story-copy reveal"><span class="eyebrow">A Straightforward Process</span><h2>Start With A Conversation.</h2><p class="body-copy">No unnecessary complexity. Just an opportunity to discuss your needs and understand what support may be appropriate.</p><a class="btn btn-primary" href="https://www.trendytaxsolutions.com.au/book-online" target="_blank" rel="noopener noreferrer">Book A Consultation {diag}</a></div><div class="story-image reveal delay1"><div class="image-frame">{image(photos['office'],'Bright office interior with natural light')}</div></div></div></section>{cta()}'''
(root/'services.html').write_text(doc('Accounting & Tax Services | Trendy Tax Solutions','Explore tax and compliance, business advisory, bookkeeping, payroll, SMSF administration, budgeting and individual tax services.',srv,'services.html'),encoding='utf-8')
for slug,name,summary,_,_ in DETAILS:
    file=service_path(slug)
    (root/file).write_text(doc(f'{name} | Trendy Tax Solutions',summary,render_service(slug,arrow,diag,cta),file),encoding='utf-8')
(root/'pricing.html').write_text(doc('Pricing | Trendy Tax Solutions','Explore indicative tax return, accounting and advisory fees and request a tailored quote.',render_pricing(arrow,diag),'pricing.html'),encoding='utf-8')
# INSIGHTS
ins=f'''<section class="section page-start"><div class="shell"><h1 class="sr-only">Insights</h1><div class="filters" role="group" aria-label="Filter Insights"><button type="button" class="filter" data-filter="all" aria-pressed="true">All Articles</button><button type="button" class="filter" data-filter="business" aria-pressed="false">Business</button><button type="button" class="filter" data-filter="bookkeeping" aria-pressed="false">Bookkeeping</button><button type="button" class="filter" data-filter="tax" aria-pressed="false">Tax</button></div><div class="insights-grid">{''.join(article_card(*it) for it in articles)}</div><div class="empty-message" id="insights-empty">No articles in this category yet.</div><p class="body-copy" style="margin-top:30px;font-size:12px">Articles are illustrative editorial drafts for client review. Confirm all advice and content before publishing.</p></div></section>{cta()}'''
(root/'insights.html').write_text(doc('Insights | Trendy Tax Solutions','Business, bookkeeping and tax insights from Trendy Tax Solutions.',ins,'insights.html'),encoding='utf-8')
# CONTACT
fields=['Tax & Compliance','Business Advisory','Bookkeeping','Payroll & Super','Business Plans','SMSF Administration','Virtual CFO','Budgeting & Cash Flow','Individual Tax Returns','General Enquiry','Accounting Services','Company Secretarial']
contact=f'''<section class="section page-start"><div class="shell"><h1 class="sr-only">Contact Our Team</h1><div class="contact-grid"><div class="contact-info reveal"><span class="eyebrow">Get In Touch</span><h2>We’re Here To Help.</h2><p class="body-copy">Reach our Hobart team using the details below or prepare an enquiry using the form.</p><div class="contact-line"><h3>Call Us</h3><a href="tel:1300968554">1300 968 554</a></div><div class="contact-line"><h3>Email Us</h3><a href="mailto:info@trendytaxsolutions.com.au">info@trendytaxsolutions.com.au</a></div><div class="contact-line"><h3>Visit Us</h3><p>162 Macquarie Street<br>Hobart TAS 7000</p><a class="text-link map-link" target="_blank" rel="noopener noreferrer" href="https://www.google.com/maps/search/?api=1&query=162+Macquarie+Street%2C+Hobart+TAS+7000">View On Google Maps {diag}</a></div><div class="contact-line"><h3>Prefer To Book?</h3><a class="text-link" target="_blank" rel="noopener noreferrer" href="https://www.trendytaxsolutions.com.au/book-online">Book A Consultation {diag}</a></div></div>
 <form class="contact-form reveal delay1" id="enquiry-form" novalidate><span class="eyebrow">Send An Enquiry</span><h2>Tell Us How We Can Help.</h2><p class="body-copy">Complete the details below. The preview prepares an email for you to review and send.</p><div class="form-grid"><div class="field"><label for="full-name">Full Name *</label><input id="full-name" name="name" autocomplete="name" required maxlength="120" placeholder="Your Name"><span class="error">Please enter your name.</span></div><div class="field"><label for="email">Email Address *</label><input id="email" name="email" type="email" autocomplete="email" required maxlength="180" placeholder="you@example.com"><span class="error">Please enter a valid email.</span></div></div><div class="form-grid"><div class="field"><label for="phone">Phone Number</label><input id="phone" name="phone" type="tel" autocomplete="tel" maxlength="45" placeholder="Optional"></div><div class="field"><label for="service">Enquiry About *</label><select id="service" name="service" required><option value="">Select A Service</option>{''.join(f'<option value="{escape(n,quote=True)}">{escape(n)}</option>' for n in fields)}</select><span class="error">Please select a service.</span></div></div><div class="field"><label for="message">Your Message *</label><textarea id="message" name="message" required maxlength="3000" placeholder="A Few Details About Your Enquiry..."></textarea><span class="error">Please add a short message.</span></div><label class="check-label"><input type="checkbox" id="privacy-consent" name="consent" required><span>I agree to share these details with Trendy Tax Solutions for the purpose of responding to my enquiry.</span></label><div class="form-actions"><button class="btn btn-primary" type="submit">Open Email Draft {diag}</button><p class="form-note">A mail application is required. No data is stored on this preview.</p></div><div class="form-status" id="form-status" role="status" aria-live="polite"></div></form></div></div></section>
<section class="section alt contact-faq-section"><div class="shell"><div class="faq-map-grid"><div class="contact-map reveal"><iframe title="Map showing 162 Macquarie Street, Hobart TAS 7000" src="https://www.google.com/maps?q=162%20Macquarie%20Street%2C%20Hobart%2C%20TAS%207000&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe><div class="contact-map-caption"><div><strong>Visit Our Office</strong><span>162 Macquarie Street, Hobart TAS 7000</span></div><a href="https://www.google.com/maps/search/?api=1&amp;query=162+Macquarie+Street%2C+Hobart+TAS+7000" target="_blank" rel="noopener noreferrer">Open In Google Maps {diag}</a></div></div><div class="contact-faq-card reveal delay1"><div class="section-head"><div><span class="eyebrow">Good To Know</span><h2>Frequently Asked Questions.</h2></div></div><div class="faq"><div class="faq-item"><button aria-expanded="false" aria-controls="faq1" type="button"><span>How Do I Arrange An Initial Conversation?</span><span aria-hidden="true">+</span></button><div class="faq-panel" id="faq1">You can contact our team through the phone number or email listed here, or use our existing booking link to request a consultation.</div></div><div class="faq-item"><button aria-expanded="false" aria-controls="faq2" type="button"><span>Can You Help With Business And Individual Tax Matters?</span><span aria-hidden="true">+</span></button><div class="faq-panel" id="faq2">Our service range includes business tax and compliance, bookkeeping and individual tax returns. Contact us to discuss your specific needs.</div></div><div class="faq-item"><button aria-expanded="false" aria-controls="faq3" type="button"><span>Where Is Your Office Located?</span><span aria-hidden="true">+</span></button><div class="faq-panel" id="faq3">You can find us at 162 Macquarie Street, Hobart TAS 7000. Please confirm appointment availability before visiting.</div></div></div></div></section>'''
(root/'contact.html').write_text(doc('Contact Our Team | Trendy Tax Solutions','Contact Trendy Tax Solutions in Hobart. Call 1300 968 554, email our team or arrange a consultation.',contact,'contact.html'),encoding='utf-8')
# ARTICLES (illustrative, not purported official publications)
article_details=[
 ('Business','Three Habits For A Healthier Business Cash Flow',photos['desk'],'Notebook and business paperwork',[('Keep A Simple Forecast','A short rolling forecast can help you understand upcoming commitments. Start with the money you expect to receive, then note your regular and occasional expenses.'),('Make Invoicing A Routine','Consistent invoicing and clear payment terms help you understand what is outstanding. Set aside time each week to review payments and follow up where appropriate.'),('Review The Numbers Regularly','A small, regular review is often more useful than an occasional deep dive. Look for changes in sales, expenses and cash balances, then ask for advice when something is unclear.')]),
 ('Bookkeeping','A Simpler Routine For Staying On Top Of Your Books',photos['workspace'],'Workspace with natural light',[('Keep Records In One Place','Choose a consistent process for collecting receipts, invoices and key business records. A simple system is easier to maintain.'),('Set A Weekly Check-In','Regular reviews help you catch missing transactions and reconcile records while they are still fresh.'),('Ask Questions Early','If an entry looks unusual, check it promptly. Accurate records help inform useful conversations with your accountant.')]),
 ('Tax','Preparing Your Records Before Tax Time',photos['architecture'],'Contemporary office buildings',[('Collect Relevant Documents','Keep income details, invoices, statements and other relevant records organised. Exactly what you need depends on your circumstances.'),('Check The Basics','Make sure information is complete and easy to follow. A little organisation can make review and preparation more straightforward.'),('Talk Through Uncertainties','Tax outcomes depend on current rules and your personal or business situation. Seek professional advice before making decisions or lodging.')]),
]
for slug,(cat,title,img,alt,parts) in zip(['cash-flow','bookkeeping','tax-readiness'],article_details):
 article=f'''<div class="article-hero"><div class="shell"><div class="article-head"><span class="eyebrow">{cat} Insights · Editorial Preview</span><h1>{title}</h1><p class="lead">A few practical ideas to help you feel more organised and informed.</p></div><div class="article-figure">{image(img,alt)}</div></div></div><section class="section"><div class="shell"><article class="article-content"><p>Good financial routines rarely need to be complicated. Consistency, clarity and a willingness to ask questions go a long way.</p>{''.join(f'<h2>{h}</h2><p>{p}</p>' for h,p in parts)}<div class="note">This article is illustrative general information for client review, not financial, accounting or tax advice. Individual circumstances and current regulations should be considered with a qualified professional.</div><a href="../insights.html" class="text-link article-back">{arrow} Back To All Insights</a></article></div></section>{cta('../')}'''
 (root/'insights'/f'{slug}.html').write_text(doc(f'{title} | Trendy Tax Solutions',f'Practical ideas about {cat.lower()} from Trendy Tax Solutions.',article,'insights.html','../'),encoding='utf-8')
privacy='''<section class="section page-start"><div class="shell privacy-copy">
<h1 style="font-size:22px;margin:28px 0 17px">PRIVACY POLICY</h1>
<p>TRENDY TAX SOLUTIONS</p>
<p>Handy Accounting Solutions Pty Ltd, as trustee for Trendy Tax Solutions  |  ABN 15 419 170 637</p>
<p>Effective date: 15 November 2026    •    Last updated: 15 November 2026</p>
<h2>1. Introduction</h2>
<p>Trendy Tax Solutions is committed to protecting the privacy, confidentiality and security of personal information entrusted to us.</p>
<p>We recognise that, as a provider of taxation, accounting, bookkeeping and business advisory services, we may be entrusted with highly confidential personal, financial and commercial information. We regard the responsible management of this information as an essential component of our professional obligations and our relationship with clients.</p>
<p>This Privacy Policy explains how we collect, hold, use, disclose, protect and manage personal information in the course of conducting our business and providing professional services.</p>
<p>For the purposes of this Privacy Policy, “Trendy Tax Solutions”, “we”, “us” and “our” refer to Handy Accounting Solutions Pty Ltd in its capacity as trustee for Trendy Tax Solutions, trading as Trendy Tax Solutions, ABN 15 419 170 637.</p>
<p>We handle personal information in accordance with applicable Australian laws and professional obligations, including, where applicable:</p>
<ul style="color:var(--ink2);padding-left:20px">
<li>The Privacy Act 1988 (Cth) and the Australian Privacy Principles (APPs);</li>
<li>The Tax Agent Services Act 2009 (Cth) and the Code of Professional Conduct administered by the Tax Practitioners Board;</li>
<li>Applicable laws governing tax file numbers and taxation information;</li>
<li>The Spam Act 2003 (Cth); and</li>
<li>Applicable professional and ethical obligations concerning confidentiality and information security.</li>
</ul>
<p>This Privacy Policy applies to information obtained through our website, professional engagements, business operations and communications with clients, prospective clients and other individuals.</p>
<p>It should be read together with any relevant engagement letter, client consent, collection notice or other contractual documentation.</p>
<h2>2. Personal Information We Collect</h2>
<p>The nature and extent of personal information we collect will depend on our relationship with you and the services being provided. We may collect and hold the following categories of information:</p>
<h3>Personal and contact information</h3>
<p>Your name, date of birth, residential or postal address, email address, telephone number, occupation, marital status and other information reasonably necessary to identify or communicate with you.</p>
<h3>Identification and regulatory information</h3>
<p>Tax file numbers, Australian Business Numbers, identification documents, company and trust details, director identification information and other information required for identity verification and regulatory compliance.</p>
<h3>Taxation and financial information</h3>
<p>Tax returns, income and expenditure records, financial statements, bank account details, assets and liabilities, investment information, loan details, superannuation information, taxation correspondence and other records relevant to your financial affairs.</p>
<h3>Business and commercial information</h3>
<p>Business ownership and structure, accounting records, operational information, financial performance, budgets, cash flow forecasts, business plans, supplier and customer information and other commercially sensitive information.</p>
<h3>Employment and payroll information</h3>
<p>Employment history, remuneration, payroll details, superannuation contributions, leave entitlements, employee records and other employment-related information required to provide payroll, bookkeeping or taxation services.</p>
<h3>Sensitive information</h3>
<p>Where reasonably necessary for a particular engagement and permitted by law, we may collect sensitive information, including health information relevant to taxation concessions, deductions or other professional advice.</p>
<h3>Digital and website information</h3>
<p>Information submitted through our website, online forms, client portals and electronic communications, together with technical information such as IP addresses, browser information and website usage data where collected through our systems.</p>
<p>We only collect personal information that is reasonably necessary for our business functions, professional engagements or compliance obligations, or where collection is otherwise permitted or required by law.</p>
<h2>3. How We Collect Personal Information</h2>
<p>We generally collect personal information directly from you or your authorised representatives. Information may be collected through:</p>
<ul style="color:var(--ink2);padding-left:20px">
<li>Client onboarding forms, engagement letters and identification procedures;</li>
<li>Meetings, telephone conversations, emails and other correspondence;</li>
<li>Documents, financial records and information supplied by you;</li>
<li>Accounting, taxation, bookkeeping and payroll systems;</li>
<li>Our website, contact forms and client communication platforms;</li>
<li>Government agencies, including the Australian Taxation Office (ATO) and the Australian Securities and Investments Commission (ASIC);</li>
<li>Banks, financial institutions, employers and superannuation funds;</li>
<li>Lawyers, financial advisers, mortgage brokers and other professional advisers; and</li>
<li>Publicly available registers and other lawful third-party sources.</li>
</ul>
<p>Where we obtain information from third parties, we do so where authorised, reasonably necessary for the provision of services or otherwise permitted by law.</p>
<p>If you provide personal information relating to another individual, such as an employee, spouse, dependant, business partner or beneficiary, you should ensure that you are authorised to provide that information and, where appropriate, make that individual aware of this Privacy Policy.</p>
<h2>4. Purpose of Collection, Use and Disclosure</h2>
<p>We collect, hold, use and disclose personal information for purposes reasonably connected with our professional services and business activities. These purposes may include:</p>
<ul style="color:var(--ink2);padding-left:20px">
<li>Preparing, reviewing and lodging income tax returns, Business Activity Statements, Instalment Activity Statements and other taxation documents;</li>
<li>Providing taxation advice, tax planning and compliance services;</li>
<li>Preparing financial statements, management accounts and financial reports;</li>
<li>Providing bookkeeping, payroll and superannuation administration services;</li>
<li>Assisting with business establishment, restructuring and advisory matters;</li>
<li>Providing budgeting, cash flow forecasting, business planning and virtual CFO services;</li>
<li>Assisting with self-managed superannuation fund accounting and administration;</li>
<li>Liaising with government agencies, financial institutions and other authorised third parties;</li>
<li>Verifying client identities and satisfying statutory, professional and regulatory obligations;</li>
<li>Administering client engagements, invoicing, billing and debt collection;</li>
<li>Managing professional risks, quality assurance and internal business operations;</li>
<li>Responding to enquiries, complaints and service requests; and</li>
<li>Providing business communications and relevant service updates where permitted by law.</li>
</ul>
<p>We may also use information for another purpose where you have given the required consent or where that use is otherwise authorised or required by law.</p>
<p>Where information is required for a particular service or legal obligation, failure to provide it may affect our ability to accept an engagement, complete work or provide accurate professional advice.</p>
<h2>5. Anonymity and Pseudonymity</h2>
<p>Where lawful and practicable, individuals may interact with us anonymously or by using a pseudonym, particularly when making general enquiries.</p>
<p>However, due to the nature of taxation and accounting services, we will generally require accurate identification and personal information before accepting or performing a professional engagement.</p>
<p>We may be unable to provide certain services without obtaining and verifying the information required by law or applicable professional standards.</p>
<h2>6. Disclosure of Personal Information</h2>
<p>We respect the confidential nature of information obtained in the course of our professional engagements.</p>
<p>We do not sell or rent client personal information to third parties for their independent marketing purposes.</p>
<p>Subject to applicable legal obligations, client authorisations and confidentiality requirements, we may disclose personal information to:</p>
<ul style="color:var(--ink2);padding-left:20px">
<li>The ATO, ASIC and other government or regulatory authorities;</li>
<li>External accountants, auditors, lawyers and other professional advisers;</li>
<li>Financial institutions and superannuation funds;</li>
<li>Accounting, taxation, payroll and practice management software providers;</li>
<li>Information technology, cloud storage, hosting and document management providers;</li>
<li>Authorised employees, contractors and outsourced service providers;</li>
<li>Professional indemnity insurers and professional advisers assisting with claims or disputes;</li>
<li>Debt collection agencies and legal representatives where reasonably necessary and legally permitted to recover outstanding fees; and</li>
<li>Other parties where you have authorised the disclosure or where disclosure is required or permitted by law.</li>
</ul>
<p>Disclosure of information relating to a client’s affairs is also subject to the confidentiality requirements of the Tax Agent Services Act 2009 (Cth).</p>
<p>Where client permission is required before disclosure to a third party, we will obtain that permission through an appropriate process, which may include our engagement letters or separate client authorisations.</p>
<p>We will not treat acceptance of this Privacy Policy alone as a substitute for any specific client permission required under applicable professional obligations.</p>
<h2>7. Outsourcing and Overseas Disclosure</h2>
<p>To support the efficient delivery of professional services, Trendy Tax Solutions may engage external service providers and outsourced personnel located in Australia and overseas.</p>
<p>Our overseas outsourcing arrangements may include service providers and personnel located in Sri Lanka and Nepal.</p>
<p>These arrangements may involve assistance with:</p>
<ul style="color:var(--ink2);padding-left:20px">
<li>Accounting and financial statement preparation;</li>
<li>Bookkeeping and transaction processing;</li>
<li>Taxation workpaper preparation and administrative support;</li>
<li>Payroll processing and reconciliation;</li>
<li>Financial reporting and related accounting tasks; and</li>
<li>Other administrative and professional support functions.</li>
</ul>
<p>Depending on the nature of the engagement, authorised overseas service providers may need access to personal, taxation, financial or business information relevant to the work they perform.</p>
<p>We take reasonable steps to ensure that outsourced service providers are subject to appropriate confidentiality, information security and data protection requirements. These may include contractual confidentiality obligations, restricted system access, access controls and oversight appropriate to the services performed.</p>
<p>We retain responsibility for the professional services provided under our engagement with clients, subject to the terms of that engagement and applicable law.</p>
<p>Before disclosing information relating to a client’s affairs to an overseas service provider, we will obtain the client’s permission where required by the Code of Professional Conduct under the Tax Agent Services Act 2009 (Cth).</p>
<p>We may also use third-party cloud software, accounting systems and information technology providers that store, process or permit access to personal information outside Australia.</p>
<p>The locations of overseas processing or storage associated with those technology providers may vary depending on the systems and services used.</p>
<p>Where practicable, we will identify relevant overseas countries in this Privacy Policy or associated privacy notices and update this information where necessary.</p>
<p>We take reasonable steps to comply with applicable cross-border disclosure requirements under the Australian Privacy Principles, including APP 8 where applicable.</p>
<p>Individuals should be aware that privacy laws and protections in overseas jurisdictions may differ from those in Australia.</p>
<h2>8. Tax File Numbers and Government Identifiers</h2>
<p>We recognise the particularly confidential nature of tax file numbers (TFNs) and other government-related identifiers.</p>
<p>We collect, use, store and disclose TFNs only where authorised by applicable law and for purposes connected with taxation, superannuation or other permitted activities.</p>
<p>We take reasonable steps to protect TFN information from misuse, interference, loss and unauthorised access, modification or disclosure.</p>
<p>We do not use TFNs as general client identification numbers or disclose them for unrelated marketing purposes.</p>
<p>Other government-related identifiers are handled in accordance with applicable laws and privacy requirements.</p>
<h2>9. Security and Storage of Personal Information</h2>
<p>We take reasonable steps to protect personal information held by Trendy Tax Solutions against misuse, interference, loss and unauthorised access, modification or disclosure.</p>
<p>Depending on the nature of the information and systems involved, our security arrangements may include:</p>
<ul style="color:var(--ink2);padding-left:20px">
<li>Secure electronic recordkeeping and document management systems;</li>
<li>Password protection, user authentication and access restrictions;</li>
<li>Limiting access to personnel with a legitimate business need;</li>
<li>Confidentiality requirements for employees and contractors;</li>
<li>Appropriate safeguards for electronic communications and information transfers;</li>
<li>Secure storage of physical records;</li>
<li>Security controls associated with third-party software and cloud providers; and</li>
<li>Review of information security practices and access arrangements.</li>
</ul>
<p>Personal information may be held in electronic files, accounting systems, secure digital platforms or physical records.</p>
<p>While we take reasonable precautions to safeguard information, no electronic system or method of communication can be guaranteed to be completely secure.</p>
<p>Where a data breach occurs or is suspected, we will assess and respond to the incident in accordance with applicable legal and professional obligations.</p>
<p>Where required by the Notifiable Data Breaches scheme under the Privacy Act 1988 (Cth), we will notify affected individuals and the Office of the Australian Information Commissioner.</p>
<h2>10. Accuracy and Quality of Information</h2>
<p>We take reasonable steps to ensure that personal information we collect, use and disclose is accurate, complete, relevant and up to date, having regard to the purposes for which it is handled.</p>
<p>Clients are responsible for providing accurate and complete information relevant to their taxation, accounting and financial affairs.</p>
<p>We encourage clients to notify us promptly of changes to their personal details, business information or financial circumstances where those changes may affect the services provided.</p>
<p>We may request additional documents or clarification where necessary to verify information or comply with professional obligations.</p>
<h2>11. Access to and Correction of Personal Information</h2>
<p>You may request access to personal information that we hold about you or ask us to correct information that is inaccurate, incomplete, outdated, irrelevant or misleading.</p>
<p>Requests should be made using the contact details provided in Section 18.</p>
<p>We may require reasonable evidence of identity before responding to a request.</p>
<p>We will respond within a reasonable period and in accordance with applicable privacy legislation.</p>
<p>Access or correction may be refused or limited in circumstances permitted by law, including where disclosure would unreasonably affect another individual’s privacy or where information is subject to legal restrictions.</p>
<p>Where required, we will provide reasons for refusing a request and explain the available complaint mechanisms.</p>
<p>We will not charge a fee for making an access request. Where permitted by law, reasonable administrative charges may apply to providing access, and we will advise you of any proposed charges beforehand.</p>
<p>We do not charge for requests to correct personal information.</p>
<h2>12. Retention and Disposal of Information</h2>
<p>We retain client records and personal information for periods reasonably necessary to fulfil our professional obligations, provide services, maintain appropriate records and comply with applicable laws.</p>
<p>Retention periods may depend on the nature of the information, services provided and relevant taxation, corporate, contractual and professional recordkeeping requirements.</p>
<p>Certain records may be required to be retained for specified statutory periods, including records maintained under taxation and tax practitioner legislation.</p>
<p>Where personal information is no longer required for any purpose for which it may lawfully be used or disclosed, and retention is not otherwise required, we will take reasonable steps to securely destroy or de-identify the information.</p>
<p>Ending a professional engagement does not automatically result in the deletion of client records where legal, contractual or professional obligations require their continued retention.</p>
<h2>13. Website, Cookies and Digital Services</h2>
<p>When you visit our website, certain technical information may be collected automatically by our website platform or service providers. This may include:</p>
<ul style="color:var(--ink2);padding-left:20px">
<li>IP addresses and general device information;</li>
<li>Browser type and operating system;</li>
<li>Pages accessed and website navigation activity;</li>
<li>Website referral information; and</li>
<li>Other technical or analytical data associated with website operation.</li>
</ul>
<p>Our website may use cookies and similar technologies to support website functionality, security, performance measurement and user experience.</p>
<p>Where website analytics, advertising or other tracking technologies are enabled, information may also be processed by third-party service providers in accordance with their applicable privacy arrangements.</p>
<p>You may adjust your browser settings to restrict or disable cookies, although some website functions may be affected.</p>
<p>Information you voluntarily submit through website contact forms or online enquiries may be used to respond to your request and communicate with you about our services.</p>
<p>Our website may contain links to third-party websites. We are not responsible for the privacy practices or content of websites operated by unrelated third parties.</p>
<h2>14. Direct Marketing</h2>
<p>From time to time, we may communicate information about our professional services, business developments, taxation updates or other matters that may be relevant to our clients or prospective clients.</p>
<p>We will undertake direct marketing only where permitted by applicable privacy and electronic communications laws.</p>
<p>You may request that we cease sending promotional communications at any time by contacting us or using an unsubscribe facility provided in a marketing communication.</p>
<p>Opting out of promotional communications will not prevent us from sending necessary communications relating to an existing professional engagement, statutory obligations or the administration of services.</p>
<p>We do not sell client contact details to unrelated third parties for their direct marketing activities.</p>
<h2>15. Automated Processing and Technology</h2>
<p>We may use accounting software, taxation applications, document processing systems and other digital tools to assist with the efficient delivery of our services.</p>
<p>These systems may support data entry, calculations, reconciliation, information processing, document preparation and administrative workflows.</p>
<p>We remain responsible for meeting applicable professional obligations when using technology in providing our services.</p>
<p>Where applicable law requires disclosure of automated decision-making arrangements that significantly affect individuals’ rights or interests, we will provide the relevant information in this Privacy Policy or an appropriate supplementary notice.</p>
<p>We will review our technology-related disclosures as relevant legal requirements and business practices evolve.</p>
<h2>16. Data Breaches</h2>
<p>Trendy Tax Solutions takes the protection of confidential information seriously.</p>
<p>If we identify or suspect a data breach involving personal information, we will take reasonable steps to investigate, assess and contain the incident and minimise potential harm.</p>
<p>Where the incident meets the notification requirements of applicable privacy legislation, we will notify the relevant regulator and affected individuals within the timeframes and in the manner required by law.</p>
<p>We may also take steps to review and strengthen relevant information security procedures following an incident.</p>
<h2>17. Privacy Complaints</h2>
<p>If you believe that we have mishandled your personal information or breached an applicable privacy obligation, you may lodge a complaint with us.</p>
<p>Complaints should be submitted using the contact details provided below and should include sufficient information to allow us to understand and investigate the matter.</p>
<p>Upon receiving a privacy complaint, we will:</p>
<ol style="color:var(--ink2);padding-left:20px">
<li>Acknowledge and assess the complaint within a reasonable timeframe;</li>
<li>Investigate the relevant circumstances;</li>
<li>Seek additional information where necessary; and</li>
<li>Communicate our findings and any proposed resolution.</li>
</ol>
<p>We aim to resolve privacy complaints promptly, fairly and transparently.</p>
<p>If you are dissatisfied with our response, or we have not resolved your complaint within a reasonable period, you may be entitled to lodge a complaint with the Office of the Australian Information Commissioner (OAIC).</p>
<p>Office of the Australian Information Commissioner<br>Website: <a class="text-link" style="display:inline;overflow-wrap:anywhere" href="https://www.oaic.gov.au/">www.oaic.gov.au</a><br>Telephone: <a class="text-link" style="display:inline;overflow-wrap:anywhere" href="tel:1300363992">1300 363 992</a></p>
<p>The OAIC is Australia’s independent national privacy regulator.</p>
<h2>18. Contact Details</h2>
<p>For enquiries about this Privacy Policy, requests to access or correct personal information, or privacy-related complaints, please contact:</p>
<p>Privacy Officer<br>Trendy Tax Solutions<br>Handy Accounting Solutions Pty Ltd, as trustee for Trendy Tax Solutions<br>ABN 15 419 170 637<br><br>Address: 162 Macquarie Street, Hobart TAS 7000, Australia<br>Telephone: <a class="text-link" style="display:inline;overflow-wrap:anywhere" href="tel:1300968554">1300 968 554</a><br>Email: <a class="text-link" style="display:inline;overflow-wrap:anywhere" href="mailto:info@trendytaxsolutions.com.au">info@trendytaxsolutions.com.au</a><br>Website: <a class="text-link" style="display:inline;overflow-wrap:anywhere" href="https://www.trendytaxsolutions.com.au/">www.trendytaxsolutions.com.au</a></p>
<p>Please include “Privacy Enquiry” or “Privacy Complaint” in the subject line of your correspondence where applicable.</p>
<h2>19. Changes to This Privacy Policy</h2>
<p>We may amend this Privacy Policy from time to time to reflect changes in our business activities, information-handling practices, technology, professional obligations or applicable legislation.</p>
<p>The updated version will be made available on our website and will identify the relevant revision date.</p>
<p>We encourage clients and other individuals to review this Privacy Policy periodically.</p>
<p>A current copy may also be requested using the contact details provided above.</p>
<p>Trendy Tax Solutions  |  Professional Taxation, Accounting and Business Advisory Services<br>© 2026 Trendy Tax Solutions. All rights reserved.</p>
</div></section>'''
(root/'privacy.html').write_text(doc('Privacy Policy | Trendy Tax Solutions','Privacy Policy of Trendy Tax Solutions.',privacy,'',''),encoding='utf-8')
print('Wrote',len(list(root.rglob('*.html'))),'HTML files')
