"""Content/data and rendering for the new public service and pricing pages.
Existing service descriptions are kept verbatim in build_pages.py.
The reference schedule is shown as indicative and not as an approved quote.
"""
from html import escape as esc

# Existing enquiry service indexes 0–9 must remain unchanged.
# slug, navigation label, summary, enquiry option, topic groups
DETAILS = [
 ('accounting', 'Accounting Services', 'Accurate financial reporting and practical accounting support for individuals and businesses.', 10, [
  ('Financial reporting', ['Financial statements for sole traders, companies, partnerships and trusts', 'Management accounts and tailored performance reports', 'Business performance, profitability and efficiency reviews']),
  ('Planning and business insight', ['Cash flow forecasts and budgets', 'Proactive tax planning support', 'Identifying business growth and risk management opportunities']),
  ('Accounting systems', ['Cloud accounting support, including Xero, MYOB, QuickBooks and Reckon, subject to the engagement', 'System setup, data migration and software training', 'Integrations and regular bookkeeping file reviews']),
  ('Ongoing support', ['Year-round accounting assistance', 'Reporting and advice tailored to your business structure and circumstances']),
 ]),
 ('tax-and-compliance', 'Tax & Compliance', 'Tax returns, BAS, GST and clear assistance with your reporting obligations.', 0, [
  ('Returns and lodgements', ['Income tax returns for individuals, companies, trusts, partnerships and SMSFs', 'Business Activity Statement preparation, review and lodgement', 'Fringe Benefits Tax and payroll tax compliance']),
  ('Planning and structuring', ['Year-end and ongoing tax planning', 'Trust and partnership distributions', 'Business succession, superannuation and asset protection considerations']),
  ('Specialist tax matters', ['Capital Gains Tax, GST, land tax and stamp duty', 'Tax-effective structuring and payroll tax support']),
  ('ATO assistance', ['Tax audits, disputes, correspondence and formal queries', 'Assistance with payment arrangements where appropriate']),
 ]),
 ('business-advisory', 'Business Advisory', 'Practical guidance on business decisions, structure and long-term goals.', 1, [
  ('Strategic planning', ['Tax planning and forecasting', 'Profitability and performance improvement', 'Financial goals and business strategy']),
  ('Business structures', ['Entity selection and establishment for companies, trusts and partnerships', 'Group structuring and restructuring for growth or exit', 'Asset protection and succession considerations']),
  ('Performance advisory', ['KPI reviews, benchmarking and profitability analysis', 'Cash flow analysis, budgets and forecasts']),
  ('Ongoing and succession planning', ['Business succession and exit planning', 'Family business and intergenerational planning', 'Regular advisory reviews by agreement']),
 ]),
 ('smsf-administration', 'SMSF Administration', 'Financial statements and tax-return preparation for self-managed super funds.', 5, [
  ('Establishment', ['SMSF setup and structuring support', 'Trust deed coordination and applicable ATO, ABN and TFN registrations', 'Suitability discussions and referral for licensed advice where required']),
  ('Annual administration', ['SMSF financial statements and income tax returns', 'Member statements, trustee minutes and resolutions']),
  ('Compliance and audits', ['Annual independent audit coordination', 'ATO correspondence, regulatory reporting and trustee obligations']),
  ('Ongoing assistance', ['Accounting support for contributions, cash flow and pension-phase documentation', 'Coordination of specialist advice when required']),
 ]),
 ('bookkeeping-and-payroll', 'Bookkeeping & Payroll', 'Reliable bookkeeping and payroll support to keep your records and obligations on track.', 2, [
  ('Bookkeeping', ['Daily transaction processing and coding', 'Bank and credit card reconciliations', 'Accounts payable, accounts receivable and management reporting', 'GST reconciliation, BAS support and catch-up bookkeeping']),
  ('Payroll & superannuation', ['Employee pay runs and payslips', 'PAYG withholding, Single Touch Payroll and payroll reporting', 'Leave entitlement tracking and superannuation calculations']),
  ('Cloud accounting', ['Xero, MYOB and QuickBooks support, subject to the engagement', 'Software configuration, data migration and chart of accounts setup']),
  ('Training and assistance', ['Training for bookkeeping and payroll workflows', 'Process improvements, software support and regular system reviews']),
 ]),
 ('company-secretarial', 'Company Secretarial', 'Practical assistance with company records, registrations and corporate compliance.', 11, [
  ('ASIC requirements', ['Annual ASIC statements and company compliance support', 'ASIC notices, renewals and change notifications']),
  ('Company establishment', ['Company registration and entity setup', 'ABN, TFN and GST registration assistance where applicable']),
  ('Corporate records', ['Director and shareholder registers', 'Share allotments, transfers and changes', 'Meeting minutes and company constitution support']),
  ('Registered office and governance', ['Registered office services where agreed', 'Corporate records and correspondence management']),
 ]),
 ('business-plans', 'Business Plans', 'Planning support for new ventures and established operations.', 4, [
  ('Business planning', ['Business goals, operating assumptions and milestones', 'Market and operational planning considerations']),
  ('Financial planning', ['Income, cost and cash flow projections', 'Budget preparation and performance measures']),
 ]),
 ('virtual-cfo', 'Virtual CFO', 'Financial insight and ongoing guidance for growing businesses.', 6, [
  ('Financial performance', ['Management reporting and financial performance reviews', 'Budgeting, cash flow and financial forecasting']),
  ('Business decisions', ['Strategic guidance and regular advisory discussions', 'Practical support with financial planning and growth decisions']),
 ]),
 ('budgeting-and-cash-flow', 'Budgeting & Cash Flow', 'Clearer forecasting, budgets and cash-flow management.', 7, [
  ('Budgeting', ['Operating budgets and financial targets', 'Revenue, expense and profitability forecasts']),
  ('Cash flow', ['Cash flow projections and working capital planning', 'Review of actual performance against forecasts']),
 ]),
 ('individual-tax-returns', 'Individual Tax Returns', 'Tax-return preparation and support for individuals.', 8, [
  ('Individual returns', ['Salary, wage and PAYG income', 'Eligible work-related deductions and other income', 'Bank interest and dividends', 'Electronic lodgement and tax position review']),
  ('More complex returns', ['Rental income and expenses', 'Shares, investment income and capital gains', 'Sole trader and ABN income; PSI considerations where applicable']),
 ]),
]
DETAIL_MAP={slug: (name,summary,idx,groups) for slug,name,summary,idx,groups in DETAILS}
# Preserve the original nine service labels and descriptions exactly; add accounting and secretarial.
ORIGINAL_SLUGS=['tax-and-compliance','business-advisory','bookkeeping-and-payroll','bookkeeping-and-payroll','business-plans','smsf-administration','virtual-cfo','budgeting-and-cash-flow','individual-tax-returns']

PACKAGES = [
 ('Individual Return','$150','For employees and individuals with straightforward income and deductible expenses.',[
  'Salary, wages and PAYG income','Standard deductions, including working from home and uniforms','Interest from banks and dividends','Electronic lodgement with the ATO','Summary of your tax position'],8),
 ('Investment & Rental','$299','For rental property owners, investment portfolios and more involved deduction claims.',[
  'Individual Return inclusions','Rental property schedules','Share portfolio and CGT calculations','Review of depreciation schedules','Negative gearing considerations','Tax planning discussion during the year'],8),
 ('Business & PSI','$599','For sole traders, contractors and individuals with personal services income or complex income arrangements.',[
  'Investment & Rental inclusions','Assessment of personal services income rules','Income from sole trading and ABNs','Review of trust distributions','Business Activity Statements','Structure review and advice'],0),
]
TABLES=[
 ('business-entity','Business & Entity Services','Annual compliance, ongoing accounting and payroll support.', ['Service','Description','Fee (from)','Frequency'],[
  ['Company Tax Return','Financial statements, income tax return and dividend minutes','$999','Annual'],
  ['Trust Tax Return','Trust accounts, income tax return and distribution minutes','$999','Annual'],
  ['Partnership Tax Return','Partnership accounts and income tax return','$950','Annual'],
  ['SMSF Administration','Financial statements, tax return and audit coordination','$1,199','Annual'],
  ['BAS Preparation','GST reconciliation and lodgement with the ATO','$150','Quarterly'],
  ['Bookkeeping','Reconciliation, categorisation and reports using Xero or MYOB','$70','Hourly'],
  ['Payroll Processing','STP lodgements, payslips and leave administration','$9.99','Per employee / pay run'],
  ['Company Secretarial','Annual statements, registered office and ASIC notices','$250','Annual'],
 ]),
 ('advisory','Advisory & Consulting','Single engagements and ongoing advisory arrangements.', ['Service','What is included','Fee','Type'],[
  ['Initial Consultation','30-minute strategy discussion and overview of tax position','Complimentary','One-off'],
  ['Tax Planning Session','Year-end planning, projections and strategic advice','$495','Per session'],
  ['Structuring Review','Review of entity structure and recommendations report','$950','Annual'],
  ['Business Advisory Retainer','Quarterly meetings, KPI reviews and ongoing guidance','$750/mo','Ongoing (min. 6 months)'],
 ]),
 ('structures','Structures','Entity establishment and structuring. Reference prices exclude GST; applicable TFN, ABN, GST and PAYGW registrations are included.', ['Structure Type','Includes','Fee'],[
  ['Pty Ltd Company','Company incorporation and ASIC registration; applicable tax registrations','$999'],
  ['Discretionary Trust (Individual Trustee/s)','Trust deed and establishment; applicable tax registrations','$999'],
  ['Discretionary Trust (Corporate Trustee)','Company incorporation, trust deed and applicable registrations','$1,250'],
  ['Unit Trust (Corporate Trustee)','Company incorporation, unit trust deed and applicable registrations','$1,250'],
  ['SMSF (Corporate Trustee)','SMSF establishment, corporate trustee, trust deed and ATO registration','$1,699'],
  ['SMSF + Bare Trust + LRBA (Corporate Trustee + Limited Recourse Borrowing Arrangement)','SMSF and corporate trustee setup, bare trust and LRBA documentation, and applicable registrations','$2,999'],
 ]),
 ('advice','Advice','Specialist tax and business or investment-structure engagements. Reference prices exclude GST.', ['Service','Duration','Fee'],[
  ['Business / Investment Structure Advice','1 hour','$550'],
  ['Tax Advice — Basic','1 hour','$250'],
  ['Tax Advice — Advance','1 hour','$499'],
 ]),
 ('other','Other','Additional services and registrations. Reference prices exclude GST.', ['Service','Details','Fee'],[
  ['ABN / GST Registration','Preparation and lodgement of the registration application with the ATO','$199'],
  ['Xero Setup / Training','Initial configuration, chart of accounts or training','$150 /hr'],
  ['Accountant Letter to Confirm Income','Formal income confirmation for lenders, visa applications or other purposes','$150'],
 ]),
]
PRICE_NOTE='Indicative reference fee schedule for client review. All fees, inclusions, availability and GST treatment must be confirmed with Trendy Tax Solutions before engagement.'
FAQS=[
 ('Do the listed fees include GST?', 'The reference schedule generally excludes GST unless otherwise specified. Confirm the total fee, including any applicable GST, with our team before work begins.'),
 ('Can I arrange a fixed fee?', 'An agreed scope and written fee quotation can clarify costs before an engagement. Complex work may require a tailored quote.'),
 ('What if my tax affairs are more complex?', 'The figures are starting points. Multiple entities, overseas matters and significant investment transactions may require additional work and a tailored quote.'),
 ('How do I pay?', 'The reference schedule lists EFT, Visa/Mastercard and BPAY, with 14-day payment terms and possible payment plans. Please confirm accepted methods and payment terms with Trendy Tax Solutions.'),
 ('Is an initial consultation free?', 'The reference schedule includes a complimentary 30-minute consultation. Our existing online booking page offers a free discovery phone call; please confirm duration and availability when booking.'),
]
def service_path(slug):
 return 'service-'+slug+'.html'

def render_service(slug, arrow, diag, cta):
 name,summary,idx,groups=DETAIL_MAP[slug]
 group_html=''.join(f'<article class="detail-card"><h3>{esc(title)}</h3><ul class="detail-list">'+''.join(f'<li>{esc(item)}</li>' for item in items)+'</ul></article>' for title,items in groups)
 related=''.join(f'<a class="detail-related" href="{service_path(s)}">{esc(n)} {diag}</a>' for s,n,_,_,_ in DETAILS if s!=slug)
 return f'''<div class="service-detail-page"><section class="section page-start detail-hero"><div class="shell"><a class="detail-back" href="services.html">← All Services</a><span class="eyebrow">How We Can Help</span><h1>{esc(name)}</h1><p class="lead">{esc(summary)}</p><div class="hero-actions"><a class="btn btn-primary" href="contact.html?service={idx}">Discuss Your Needs {diag}</a><a class="btn btn-outline" href="pricing.html">View Pricing {arrow}</a></div></div></section>
 <section class="section"><div class="shell"><div class="section-head"><div><span class="eyebrow">Service Details</span><h2>What We Can Help With.</h2></div><p class="body-copy">The scope of support is tailored to your circumstances and agreed with our team before work begins.</p></div><div class="detail-grid">{group_html}</div></div></section>
 <section class="section alt"><div class="shell"><div class="section-head"><div><span class="eyebrow">Explore More</span><h2>Related Services.</h2></div><a class="text-link" href="services.html">All Services {diag}</a></div><div class="detail-related-grid">{related}</div></div></section>{cta()}</div>'''

def render_pricing(arrow,diag):
 cards=[]
 for i,(name,price,desc,items,idx) in enumerate(PACKAGES):
  cls='price-card price-card--featured' if i==1 else 'price-card'
  badge='<span class="price-badge">Popular package</span>' if i==1 else ''
  cards.append(f'''<article class="{cls}">{badge}<h3>{esc(name)}</h3><p class="price-description">{esc(desc)}</p><div class="price-amount"><span>Starting from</span><strong>{price}</strong><small>Per return · reference fixed-fee package</small></div><ul class="price-inclusions">{''.join(f'<li>{esc(t)}</li>' for t in items)}</ul><a class="btn {'btn-light' if i==1 else 'btn-outline'}" href="{'contact.html?service='+str(idx) if i==2 else 'tel:1300968554'}">{'Get A Quote' if i==2 else 'Call To Book'} {diag}</a></article>''')
 sections=[]
 for id,title,desc,cols,rows in TABLES:
  th=''.join(f'<th scope="col">{esc(c)}</th>' for c in cols)
  body=''.join('<tr>'+f'<th scope="row">{esc(row[0])}</th>'+''.join(f'<td>{esc(c)}</td>' for c in row[1:])+'</tr>' for row in rows)
  note='<p class="price-table-note">Applicable TFN, ABN, GST and PAYGW registrations are included in the reference structure fees.</p>' if id=='structures' else ''
  sections.append(f'<section class="price-table-section" id="{id}"><h2>{esc(title)}</h2><p class="body-copy">{esc(desc)}</p><div class="price-table-scroll" tabindex="0" role="region" aria-label="{esc(title, quote=True)} pricing table"><table class="price-table"><caption class="sr-only">{esc(title)} reference fees</caption><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>{note}</section>')
 faq=''.join(f'<details class="pricing-faq-item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in FAQS)
 jumps=''.join(f'<a href="#{id}">{esc(title)}</a>' for id,title,_,_,_ in TABLES)
 return f'''<div class="pricing-page"><section class="section page-start detail-hero pricing-hero"><div class="shell"><span class="eyebrow">Transparent Pricing</span><h1>Clear Fees.<br><em>Confident Decisions.</em></h1><p class="lead">Explore indicative fees for tax returns, accounting and advisory support. We believe the scope and cost of an engagement should be clear before work begins.</p><div class="hero-actions"><a class="btn btn-primary" href="#tax-packages">Explore Fees {arrow}</a><a class="btn btn-outline" href="contact.html">Request A Quote {diag}</a></div><div class="price-highlights"><span><strong>Fixed-fee options</strong>Scope agreed upfront</span><span><strong>Clear inclusions</strong>Understand your service</span><span><strong>Tailored quotes</strong>For complex engagements</span><span><strong>Hobart, TAS</strong>Trendy Tax Solutions</span></div></div></section>
 <section class="section" id="tax-packages"><div class="shell"><div class="section-head"><div><span class="eyebrow">Individual Returns</span><h2>Tax Return Packages.</h2></div><p class="body-copy">Choose the package that best reflects your circumstances and ask our team to confirm your fee.</p></div><p class="price-review-note" role="note">{PRICE_NOTE}</p><div class="price-grid">{''.join(cards)}</div></div></section>
 <section class="section alt pricing-tables"><div class="shell"><div class="section-head"><div><span class="eyebrow">Full Fee Schedule</span><h2>Business &amp; Specialist Services.</h2></div></div><nav class="price-jumps" aria-label="Pricing categories">{jumps}</nav>{''.join(sections)}</div></section>
 <section class="section price-promise"><div class="shell"><div><span class="eyebrow on-dark">Our Approach</span><h2>Clarity at every step.</h2><p>Ask us about scope, inclusions, timing and fees before proceeding. For complex matters, our team can discuss an appropriate quote for your circumstances.</p></div><ul><li>Clear scope and fees before an engagement</li><li>Consultation and tailored quotations</li><li>Practical, professional guidance</li></ul></div></section>
 <section class="section alt"><div class="shell"><div class="section-head"><div><span class="eyebrow">Common Questions</span><h2>Pricing FAQ.</h2></div></div><div class="pricing-faq-grid">{faq}</div></div></section>
 <section class="cta-band"><div class="shell"><div><span class="eyebrow on-dark">Let's Start A Conversation</span><h2>Arrange A Consultation.</h2></div><div class="price-cta-actions"><a class="btn btn-light" href="https://www.trendytaxsolutions.com.au/book-online" target="_blank" rel="noopener noreferrer">Book A Consultation {diag}</a><a class="btn btn-light" href="tel:1300968554">Call 1300 968 554</a><a class="btn btn-light" href="mailto:info@trendytaxsolutions.com.au">Send An Email</a></div></div></section></div>'''
