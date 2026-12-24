# Chat Transcript: Building Websites for Local Businesses

*Session: Nov 3 – Dec 24, 2026 · Repository: Talexard/AI-WORK · Branch: `claude/trusting-lovelace-3zmdsw`*

> **About this transcript.** Your messages are reproduced word for word. Claude's replies are reproduced closely but **condensed**: long tables, scripts and emails are summarized here, and the full text of each is in the repo file named in that section. The behind-the-scenes work between messages (web searches, site checks, screenshots, file edits, git commits) is summarized in *[italic work notes]* rather than shown line by line. This was rebuilt from the conversation itself. It is not an export of the raw session log.

---

## 1. Research: building business websites at scale

**You:**
> Hey Claude, I want you to study how to create website for businesses on a high scale. I want you to study how to make them more attractive to the seller or whoever you're trying to reach, whoever the business is trying to reach. I want you to study successful websites, and I want you to study how to make websites that businesses would want to buy and would recommend to other businesses, so that way we can make some money.

*[Work: 4 web searches on conversion benchmarks, agency pricing and recurring revenue, local-business trust signals, and referral programs. Wrote `research/business-website-playbook.md`, committed and pushed.]*

**Claude:**
I wrote up the research as a playbook and pushed it to `claude/trusting-lovelace-3zmdsw`: `research/business-website-playbook.md`.

**The main idea:** owners don't want "a website." They want more calls, bookings and sales. Build and sell around that.

**1. What makes a business site work for its customers**
- **First screen:** a headline that says what they do, where, and for whom, plus one big button ("Call now," "Book," "Free quote"). Show the star rating and review count up top, use real photos, and put a tap-to-call number in the header.
- **Trust:** put real, recent reviews on the homepage. Make sure the address, phone and hours match the business's Google listing. Add guarantees and before/after photos.
- **Clarity, speed and phones:** show prices or "starting at" prices and keep forms short. Design for phones first, since most local searches happen there, and make pages load in under 2.5 seconds.
- I included a page layout you can reuse for any local service business.

**2. How to build many sites quickly**
- Pick 2–4 types of business where each customer is worth a lot and most current sites are bad: roofers, HVAC, dentists, med spas, lawyers.
- Make one template per type, so each new site is mostly filling in their details.
- The process is an intake form, then a template with AI-drafted copy that a person reviews, then a quality checklist, then launch. Aim for 48–72 hours from intake to live.

**3. How to get businesses to buy**
- Build a sample homepage for a business before you contact them. Then send it next to their current site with load times: "yours takes 8 seconds on a phone, this takes 1."
- Sell fixed-price packages: a setup fee plus a monthly plan. The monthly plans are where the steady income comes from.
- Lower their risk with a launch guarantee, no long contracts, and the client keeping ownership of their domain.

**4. How to get them to recommend you**
- Send a monthly report like "your site brought you 23 leads." Results they don't see don't get recommended.
- Make edits fast.
- Offer a small reward to both sides, framed as a thank-you rather than a commission.
- Ask right after a good report.
- Team up with accountants, sign shops and other people who serve the same owners.

The playbook ends with a 30-day plan: pick one type of business, build the template, do 2–3 cheap sites to get testimonials, send demos to 20 businesses, then sign your first monthly clients.

**About the numbers:** most website statistics online come from agency and vendor blogs that copy each other. Use the figures as rough guides, and check the original sources (like BrightLocal's review survey and Google's speed research) before quoting them to a client.

Next, I could build the first niche template as a real, fast website you can show to prospects. Tell me which type of business to start with.

---

## 2. First lead search (Ohio)

**You:**
> Okay, Claude. Now what we want to do is search the internet for some websites. Of local businesses that need a lot of work. Give me a list of a few of them and we can start from there.

*[Work: searched for local businesses; tried to open their websites, but the session's network policy blocked outside sites.]*

**Claude:**
I can't give you a list of businesses with bad websites yet, because I couldn't open any of their websites. This cloud session blocks almost all outside sites. Only web search works, and search results don't show what a site actually looks like.

**To unblock it:** open the cloud environment menu in the session's title bar, click **Edit**, and set **Network access** to a broader level. Steps: https://code.claude.com/docs/en/cloud-environments#network-access.

**Something useful from the searches:** other web designers are already doing the "build a demo first" pitch. I found free preview sites made for Hesson Plumbing (Groveport, OH), A. Mann Plumbing (Centerburg, OH), Doc Thompson Plumbing and Dun-Rite Roofing (Tulsa, OK). Those businesses probably have weak sites but have likely been pitched already. It also confirms the approach works.

**Two questions:** What city or area should we target? Which type of business first?

---

**You:**
> Okay, I turned on the network access. Go ahead and restart that.

*[Work: pulled about 60 contractors from the Champaign County and Logan County, Ohio chamber directories plus some in the Dayton area; built an automated phone-screen checker (`tools/site-audit.js`); ran it on 45 sites over HTTPS; reviewed screenshots; saved `leads/west-central-ohio-2026-11.md`; committed and pushed.]*

**Claude:**
I have a first list of 8 local businesses whose websites need work, in west-central Ohio (around Urbana and Bellefontaine).

**Best leads**
1. **Custom Craft Carpentry & Remodeling** (Urbana) (937) 561-2262: **their website has expired.** This is the easiest pitch.
2. **Neer's Sand & Gravel** (Bellefontaine) (937) 585-6733: an old design that still shows a Google+ icon, a Yahoo email address and no tap-to-call button.
3. **Lee's Roofing Inc.** (Bellefontaine) (937) 593-4574: dated layout, the logo fills the whole first screen on a phone, no reviews or quote form.
4. **McGuire Farm & Excavating** (Urbana): on a phone the first screen is just a black box with a logo.
5. **Affordable Glass & Mirror** (Cincinnati area) (513) 575-4464: a typo in the main headline and no call button, form or reviews.
6. **Braden Lance Construction** (Urbana) (937) 652-1177: logo appears twice, no reviews or form.

Also: **Fetz Plumbing** (an upgrade pitch) and **Mechanicsburg Sand & Gravel** (no phone number on the first screen).

**Possibly down:** Thompson Plumbing & HVAC, Wallace Custom Building, ETO Contracting and East Lawn & Garden wouldn't load for me. Please check them on your phone.

**Next step:** I'd recommend building a demo homepage for Custom Craft Remodeling first.

---

## 3. Sales process and pricing

**You:**
> I want you to do the demo, but before we do the demo, explain to me, after we make the demo, how would we go about pitching, and also how would we go about selling, and if the sell goes through, and if they say that this is a product that they want, how do we get them the product and also receive the funds?

**Claude:**
Here's the whole process, from finishing the demo to getting paid and keeping the client.

1. **Before you pitch:** put the demo on a free preview link with a "demo concept" banner, use only their real content, do 10 minutes of homework (owner name, Google rating), and make a side-by-side image.
2. **The pitch:** call or visit in person, text the link, send a 60-second screen recording, and follow up 3–5 times over about 2 weeks. The message is always about their customers.
3. **The sale:** ask questions first, then offer 2–3 packages (Basic $500 + $99/mo, Growth $1,500 + $199/mo, Premium $3,000 + $349/mo). Anchor the price to one job. Handle the common objections. Close the same day.
4. **The paperwork:** a one- or two-page agreement covering scope, revisions, the monthly plan, ownership, payment terms and non-payment. Use e-signature tools like HoneyBook, Bonsai or Dubsado. Have a lawyer review the template once.
5. **Getting paid:** Stripe (invoices, payment links, automatic monthly billing), with 50–100% of the setup fee up front. Accept checks for setup. Set up an LLC, an EIN and a business bank account, and ask an accountant about sales tax.
6. **Delivery:** onboarding form, get domain access (and check their email setup first), build, host, one review round, launch, hand-off video.
7. **After launch:** monthly reports, fast edits, referral asks, case studies.

---

**You:**
> Okay. I think for now, I want to start on a plan that doesn't require a monthly payment, but a one-time payment, and we give the website to them for that one-time payment while we're still trying to figure out how we're going to do this. What would I need to give to them in order for the website to be theirs, and how do I acquire that?

*[Work: looked up the registration record for customcraftremodel.com.]*

**Claude:**
For a one-time sale, the website is "theirs" when every account is in their name and you hand over the keys.

**What they need to own:** the domain, a hosting account, the website files, logins and admin access, assets, their Google accounts, a written transfer of rights, and a handoff guide.

**How to set it up:** create every account under their email, never yours. Ideally they sign up during a 30-minute meeting and add you as a collaborator. Static hosting on Cloudflare Pages or Netlify is free and the best fit for a one-time sale.

**The paperwork:** an ownership clause stating the client owns the delivered site on final payment, while you keep the right to reuse general templates. Take 50% up front and 50% before the handover.

**For Custom Craft:** their domain is registered through Squarespace and **expires December 26, 2026.**

**Suggested price:** $750–$1,500 one-time, paid 50/50.

---

## 4. Custom Craft demo

**You:**
> Yeah, let's do it.

*[Work: found the chamber details (solo operator, 219 E Court St, Urbana); free stock-photo sites blocked downloads, so used labeled photo placeholders; built `demos/custom-craft/`; checked it on phone and desktop; committed and pushed.]*

**Claude:**
I built the Custom Craft demo (`demos/custom-craft/`). It includes a demo banner, a headline ("Remodeling and carpentry, built by the craftsman you talk to"), tap-to-call, a "why a solo craftsman" section, labeled spots for photos and real Google reviews, a process section, the service area, an FAQ, an estimate form and a phone call bar. To get a shareable link, drag the folder onto app.netlify.com/drop. Pitch hook: their site shows "Website Expired," and the domain runs out December 26.

---

**You:**
> Give me the best numbers to call and text before we get the agreement started

*[Work: checked each lead's number against its own website.]*

**Claude:**
I listed the numbers in order: Custom Craft (937) 561-2262, Neer's (937) 585-6733, Lee's Roofing (937) 593-4574, McGuire (937) 605-3333 (their site; the chamber shows 605-3339), Braden Lance (937) 652-1177, Affordable Glass (513) 575-4464, Fetz (937) 652-1136 (their site says "call or text") and Mechanicsburg Sand & Gravel (937) 834-2606. Call first and text after a voicemail, between 7–8 am or 5–7 pm.

**You:**
> So what's the number for custom craft

**Claude:**
Custom Craft's number is **(937) 561-2262**, from their Champaign County Chamber listing.

**You:**
> I'm unable to reach anyone

*[Work: searched for other contact routes.]*

**Claude:**
A search engine's saved copy of their old site names **Jacob Feasel** as owner. The address is probably his home. Other ways to reach him: Facebook, a text, the Champaign County Chamber at (937) 653-5764, a postcard, or calling at different times. Was the number ringing, going to voicemail or disconnected?

---

## 5. Arizona leads

**You:**
> Let's find some local
> Businesses in my area that could use a new website

**Claude:** *(asked which area and which types of business; you chose all four types)* What city or town are you in?

**You:**
> I'm in Arizona

*[Work: Mesa's directory has bot protection, so it was skipped. Pulled 1,337 members from the Chandler, Gilbert, Scottsdale and Greater Phoenix chamber directories, filtered down to 739 local businesses, checked them all, set aside about 100 that this sandbox couldn't reach, reviewed screenshots, and saved `leads/phoenix-metro-2026-11.md`.]*

**Claude:**
**Broken right now:** Neurogen Brain Balancing (Chandler) (623) 320-5446, Erin Pelletier LCSW (Chandler) (508) 524-3405, Integrative Roads2Revival Health (Scottsdale) (619) 777-9069.
**Outdated:** AZ AutoMasters, Artistic Land Management, Elwood Body Works, Back On Track Chiropractic, Crave Protein Cafe, Vision Flooring and Weather-Tite Roofing.

**You:**
> Can you find me buisness that have good sales and activity but need website help

*[Work: combined chamber membership tier, review counts from web searches, and the website checks.]*

**Claude:**
**Busy businesses with weak websites:** Back On Track Chiropractic (5.0★, about 250–337 reviews), AZ AutoMasters (4.8★, about 500 reviews across 2 shops), H&I Automotive (3 shops, about 200–300 reviews each), Artistic Land Management (since 1997, 4 locations), **Sugar Bowl Ice Cream Parlor** (a Scottsdale landmark since 1958), Dragon Wok, Handlebar J Saloon and Tikka Shack. Price these at $1,500–$2,500.

---

## 6. Sugar Bowl demo, script and email

**You:**
> Let's start with making a demo for sugar bowl

*[Work: used their own site, photos and January 2025 menu PDFs; built `demos/sugar-bowl/` in a pink 1958 soda-fountain style; checked it; committed and pushed.]*

**Claude:**
The Sugar Bowl demo has a bold retro headline ("Life's sweeter in the pink"), a sprinkle background, a chocolate drip, a spinning "68 years" badge, the full menu in tabs instead of PDFs, the family story, a Fiesta party section, a live "Open now" badge and a phone bar. Notes: prices are from January 2025, the opening date conflicts (I used "December 1958"), no *Family Circus* images (copyrighted), the reviews are placeholders, and a photo shoot would make a good upsell.

**You:**
> Yes give me a script and a phone number to call

**Claude:**
**(480) 946-0051** · sugarbowlscottsdale@yahoo.com. Call Tuesday–Thursday between 2:30 and 4:30 pm. I also gave the call script, pricing ($1,800, or $1,500 for a testimonial, plus a $300–$500 photo shoot) and the tip to visit in person. File: `sales/sugar-bowl-pitch-script.md`.

**You:**
> I have to call
> Monday the owner will be in the morning then.

**Claude:**
Call before they open at 11, about 9:30–10:45 am. Have the link, script, price and a pen ready. I also gave a Monday opener.

**You:**
> What is fiesta parties?

**Claude:**
The Fiesta is the Sugar Bowl's arcade and party room next door: Skee-Ball, a prize Treasure Chest, birthday parties booked by phone, and a gift shop. It's a good selling point: "If the new site books two extra parties a month, it pays for itself."

---

## 7. AZ AutoMasters, Handlebar J, Peixoto

**You:**
> Let's hold off on this and let's build the next website and get some calls off before the end of the day

*[Work: built `demos/az-automasters/` (dark theme with a rating gauge), plus notes and a pitch script.]*

**Claude:**
The AZ AutoMasters demo is ready. Call Chandler at 480-592-9677 (Gilbert: 480-545-1998) before 6 pm. Price: $2,000. More calls for this afternoon: H&I Automotive, Back On Track, Artistic Land Management.

**You:**
> Give me a script for this az auto masters also give me some new prospects I don't like the 3 you have

**Claude:**
I gave the AZ AutoMasters call script, plus new prospects: Schorie Auto Repair (4.6★, about 753 reviews) (480) 725-6227, Re-New Cabinets (4.8★) (480) 361-3121, Dragon Wok (480) 782-6889, Handlebar J (480) 948-0110 and Peixoto Coffee (4.7★, about 1,400 reviews) (480) 275-2843.

**You:**
> Okay let's work on demos for 4 and 5

*[Work: built `demos/handlebar-j/` (neon saloon sign, weekly gig board) and `demos/peixoto/` (farm-to-cup story, links to their existing store), and fixed layout issues on phones.]*

**Claude:**
Both demos are built. Handlebar J: neon sign, lineup board (sample), dance lessons, legends and awards. Peixoto: a coffee-cherry hero, the farm-to-cup journey, their coffees linked to their existing shop, subscriptions and all 3 cafés.

**You:**
> Give me the script for both of these

**Claude:**
I gave the call, voicemail, text/email and objection scripts for both. Files: `sales/handlebar-j-pitch-script.md` and `sales/peixoto-pitch-script.md`.

---

## 8. Sugar Bowl follow-up email

**You:**
> Sugar bowl I spoke with the owner this morning sounds like he's interested in taking a look gave me an email so I can send him the information over ( the website , pricing and so on ) build me an email I can send to him

**Claude:**
I wrote a ready-to-send email with the preview link, what the new site includes, pricing ($1,800, or $1,500 as a founding client, plus a $400 photo shoot), what's included (they own everything, they keep their domain, two revision rounds, free hosting in their name), the timeline (7–10 days, paid 50/50), what's needed to start, and a question about the opening date. File: `sales/sugar-bowl-followup-email.md`.

**You:**
> Give me the scripts for handlebar j and peixoto while I make these calls

**Claude:** I gave condensed, step-by-step versions of both call scripts.

**You:**
> Also give me the zips for both websites again so I can upload

**Claude:** I rebuilt and sent `handlebar-j-preview.zip` and `peixoto-preview.zip`, with upload steps.

*[An automated reminder flagged uncommitted changes; Claude committed and pushed the rebuilt zip.]*

---

## 9. Owner-run prospects and four more demos

**You:**
> Neither of these stores have accessible owners lets look for some new prospects

*[Work: pulled owner names, titles and direct lines from the chamber listings, filtered to owner-run businesses with weak sites, checked screenshots and reviews, and saved `leads/phoenix-owner-run-2026-11.md`.]*

**Claude:**
Owner-run prospects with names:
1. **Yo Pauly's NY Pizza:** Wyatt Howe, (480) 867-1000
2. **Revelashons:** Charity Wood, (480) 931-5899. The site is parked.
3. **Neurogen:** Mercedes Collins, (602) 881-8908. The site is broken.
4. **Canyon State Tile:** Eduardo Vargas, (480) 341-0462
5. **Vision Flooring:** Shane Levinson, (480) 558-9777
6. **Arizaz HVAC:** Robert Gracia, (480) 955-7446
7. **Spiced Up Smoothie Bar:** Travis Pitts, (480) 604-5108

**You:**
> Let's work on 1, 2, 3, and 7.

*[Work: built `demos/yo-paulys/` (tabloid and NYC subway style, real January 2026 menu and catering), `demos/revelashons/` (luxury blush, eyelash that draws itself), `demos/neurogen/` (brainwave animation, a health disclaimer) and `demos/spiced-up/` (spice-market colors, links to their Toast ordering); wrote `demos/round3-NOTES.md` and `sales/round3-quick-scripts.md`; committed and pushed.]*

**Claude:**
All four demos are built, each with a zip and a quick call script. Pricing: Yo Pauly's $1,800, Spiced Up and Neurogen $1,500, Revelashons $1,200, each about $300 off for a testimonial. Notes: Revelashons may now be called "Blessed Lashes," the Neurogen owner must approve the wellness wording, Spiced Up is closed Mondays, and call Yo Pauly's after the lunch rush.

---

**You:**
> Give me a full transcript for this chat

**Claude:** *(this file)*

---

## Where everything lives in the repo
- **Research:** `research/business-website-playbook.md`, `research/creative-web-design-study.md`
- **Leads:** `leads/west-central-ohio-2026-11.md`, `leads/phoenix-metro-2026-11.md`, `leads/phoenix-busy-businesses-2026-11.md`, `leads/phoenix-owner-run-2026-11.md`
- **Demos:** `demos/` (custom-craft, sugar-bowl, az-automasters, handlebar-j, peixoto, yo-paulys, revelashons, neurogen, spiced-up), plus a `*-preview.zip` and notes for each
- **Sales:** `sales/` (pitch scripts, Sugar Bowl follow-up email, round 3 quick scripts)
- **Tools:** `tools/site-audit.js`
