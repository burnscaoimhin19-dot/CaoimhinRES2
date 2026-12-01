# MYHM: Belfast Tee drafts (for review)

Reviewed on 1 December 2026, from:
- **Shopify:** mayhemeire.com (homepage on a 390px mobile view, plus the shipping and refund policies). `/products.json` returns no products, so the store is still a pre-launch landing page with no product page, price or size selector yet.
- **Instagram:** @myhm.eire (bio, link and the 12 most recent posts).
- **Assets:** the 15 photos and 1 video uploaded to this chat, referred to below by their filenames.

**Launch status (confirmed on the site):** "First drop — coming soon." The site gives no date or price. All calls to action below therefore point to the waitlist.

---

## Missing facts (needed before anything goes live)

| Fact | Where it's needed | Status |
|---|---|---|
| Launch date and time | Pinned post 3, site hero, email | **Missing** |
| Price | Pinned post 3, drop-details block | **Missing** |
| Sizes offered | Drop-details block, size guide | **Missing** |
| Fit (regular, boxy or oversized) and chest/length measurements per size | Size guide, pinned post 2 | **Missing** |
| Fabric and weight (GSM) | Drop-details block | **Missing**. The site's meta description mentions "Sorona fabric". Don't repeat that claim unless this blank tee actually uses it. |
| Model height and size worn in the gym shots | Pinned post 2 | **Missing** |
| Print method (DTG, screen print, etc.) | Drop-details block (optional) | **Missing** |
| Landmarks in the skyline artwork | Pinned post 2, slide 5 | **Confirm with the designer.** It looks like Samson & Goliath, City Hall, the Albert Clock and Titanic Belfast. |
| Production and delivery | Drop-details block | **Confirmed** in the shipping policy: printed to order, 2–5 business days' production, ships to the UK and the Republic of Ireland, delivery cost shown at checkout |
| Returns | Size guide | **Confirmed** in the refund policy: 30 days for unworn items, and no direct size swaps (return the item and reorder) |

---

## 1. Mobile buying journey: five fixes

Journey checked: the Instagram bio link opens the homepage, the visitor scrolls the page and reaches the waitlist. There is no product page yet. These fixes get the page ready for the visitor who will be asked to buy on launch day.

### Fix 1: Show the print in colour
**Where:** the homepage hero and the *Roots* street image. In both, the theme renders the photo in greyscale.
**Problem:** The first thing a phone shows is a black-and-white photo, so the blue skyline print, which is the product's whole selling point, is invisible. In the mobile render, the two *In the detail* images also loaded as empty dark boxes.
**Edit:** Theme > Customise > the hero section. Turn off the image's greyscale/overlay setting. If the theme has no such setting, remove the `filter: grayscale` line from the theme's custom CSS. If you want to keep the mood, keep the street shot in black and white but use a colour photo in the hero (`myhm-belfast-tee-back-worn.jpg` or the colour flat lay `myhm-belfast-tee-back-flat.jpg`). Then open the *In the detail* section on a real phone. If the images are still blank, re-select them in the section and set them to load eagerly, not lazily.

### Fix 2: Replace the page title and link preview
**Where:** Online Store > Preferences > *Homepage title* and *Homepage meta description*. Change the social sharing image there too.
**Problem:** The homepage title is currently `www.mayhemeire.com/?utm_source=ig&utm_medium=social&utm_content=link_i`. That text appears in browser tabs, Google results and every link preview in WhatsApp or iMessage. The meta description also promises "performance tanks, sweatshirts… Sorona fabric… sustainable on-demand production", none of which is part of this drop.
**Replacement copy:**
- **Title:** `MYHM — Make Your Hard Work Matter | Belfast`
- **Meta description:** `MYHM is a Belfast-born clothing brand. The first drop, the Belfast Tee, is printed to order and coming soon. Join the list to hear first.`
- **Social image:** `myhm-belfast-tee-back-flat.jpg` (in colour)

### Fix 3: Add a "Drop details" block under *First drop*
**Where:** Theme > Customise > the *01 First drop* section. Add a text or collapsible-row block directly under the three images.
**Problem:** A visitor can see the tee but can't tell what it costs, how it fits, what it's made of or when they can buy it. They have nothing to decide on, so they leave without joining the list.
**Replacement copy** (fill in the bracketed fields before publishing):

> **The Belfast Tee**
> Black. Blue BELFAST skyline on the back, MYHM skyline wordmark on the chest, small MYHM mark on the sleeve.
> **Fit:** [regular / boxy]. [Name] is [height] and wears [size].
> **Sizes:** [S–XXL]. [Size guide →]
> **Fabric:** [100% cotton, ___ gsm]
> **Price:** £[__]
> **Made to order:** printed after you buy and dispatched in 2–5 business days. Ships to the UK and Ireland.

### Fix 4: Publish a size guide before launch
**Where:** Online Store > Pages > *Add page*, named "Size guide". Link it from the drop-details block, and from the size selector on the product page when it's created. Add it to the footer menu under Navigation > Footer.
**Problem:** The refund policy says MYHM can't swap sizes, so a customer who picks the wrong size has to post the tee back and reorder. Without measurements, a first-time buyer either guesses or doesn't buy.
**Replacement copy:**

> **Size guide: the Belfast Tee**
> Measured flat, in cm. Chest is armpit to armpit. Length is the top of the shoulder to the hem.
> | Size | Chest | Length |
> |---|---|---|
> | S | [ ] | [ ] |
> | M | [ ] | [ ] |
> | L | [ ] | [ ] |
> | XL | [ ] | [ ] |
> **How it fits:** [e.g. true to size with a relaxed body. Size up for a boxier look.]
> **Between sizes?** Measure a tee you already like, lay it flat and compare.
> Each tee is printed to order, so we can't swap sizes directly. Unworn tees can be returned within 30 days. [Full refund policy →]

### Fix 5: Make the waitlist promise specific, and the hero headline readable
**Where:** the hero headline and the *05 The list* section.
**Problems:**
- On mobile, the animated headline renders as fragments ("MAKE – OUR") for the first second or two. Screen readers also read it as doubled letters ("MMaakkee…").
- "Join the list" doesn't tell people what they'll get from it.

**Edits:**
- Turn off the headline animation, or set it to show the full line first.
- Replace the line under *Be first in.* with: `One email when the Belfast Tee goes live, with the date, the price and the size guide. That's it.`
- Change the button from **Sign up** to **Tell me when it drops**.
- Change the hero button from **Get drop updates** to **Get first access**.

**Instagram consistency.** The site says "First drop", but recent posts say "Issue 01" and "Waitlist in bio", and one says "🚨 THE COUNTDOWN IS ON… Something BIG". Pick one name for the drop and use it in every post, and leave out "countdown" until there's a date. I'd suggest this bio:

> Belfast. Made of here. Worn anywhere.
> Make Your Hard Work Matter.
> First drop: the Belfast Tee. Get first access ↓

Link: `https://mayhemeire.com/#signup`. That jumps straight to the email form, and UTM tags can be added to it if you want.

---

## 2. Three pinned Instagram posts

Format: carousels at 1080 × 1350 (4:5). Keep text clear of the bottom 250px of each slide, where Instagram's caption overlay sits. For on-image type, use the site's condensed sans in off-white (matching *FIRST DROP / BE FIRST IN*). Use one line per slide, and never set type over the print.

### Pin 1: Meet MYHM
**Purpose:** explain what the name means, using one real moment from the shoot. The photos were taken at 9pm (the clock in the frame says 9:00), and 12 November 2026 was a Thursday.

| Slide | File | Crop | On-image text |
|---|---|---|---|
| 1 | `IMG_2026_11_12-9_00_41_7740p.m._D8289306.jpeg` | 4:5. Keep the clock and the BELFAST back print in frame, and trim the ceiling. | **9pm on a Thursday.** |
| 2 | Type only, black background | Stacked letters, as on the site's *The name* section | **M**ake **Y**our **H**ard **W**ork **M**atter |
| 3 | `IMG_2026_11_12-9_02_01_7520p.m._AF6F6A19.jpeg` | 4:5, from the chest to the trainers | **The work doesn't stay in the gym.** |
| 4 | `IMG_0396.jpeg` | 4:5, centred on the back print, with the bagged tees kept in | **Belfast-born. First drop soon.** |

**Caption:**
> MYHM stands for Make Your Hard Work Matter.
>
> It started in Belfast, in gyms like this one, at hours like these. The work you put in doesn't stay there. It shows up in how you graft, how you carry yourself and what you build next.
>
> Clothing for all of it. The first drop, the Belfast Tee, is coming soon.
>
> First access → link in bio.

### Pin 2: The Belfast Tee
**Purpose:** show the garment and how it fits.

| Slide | File | Crop | On-image text |
|---|---|---|---|
| 1 | `IMG_0487.jpeg` (back flat lay on the gym floor, with kettlebell and plate) | 4:5, with the print centred | **The Belfast Tee.** |
| 2 | `IMG_0480.jpeg` | Tight crop on the chest wordmark, cutting out the face and phone | **Front: MYHM skyline wordmark.** |
| 3 | `IMG_0397.jpeg` | Tight crop on the right sleeve mark only. The shipping sticker on the chest must be out of frame. | **Sleeve: small MYHM mark.** |
| 4 | `IMG_2026_11_12-9_02_01_7520p.m._AF6F6A19.jpeg` | Full length, 4:5 | **[Name] is [height], wears [size].** |
| 5 | `IMG_2026_11_12-9_00_41_2680p.m._109ACFA3.jpeg` | Back view, 4:5 | **Back: Belfast, in blue.** |

**Caption:**
> Belfast on the back. MYHM on the chest. A small mark on the sleeve.
>
> The skyline runs under the lettering: [Samson & Goliath, City Hall, the Albert Clock, Titanic Belfast — confirm]. It's printed in blue on black, so it reads from across the gym floor.
>
> Fit: [regular/boxy]. [Name] is [height] and wears [size]. The full size guide goes live with the drop.
>
> First access → link in bio.

### Pin 3: How to get yours (pre-launch version)

| Slide | File | Crop | On-image text |
|---|---|---|---|
| 1 | `IMG_0396.jpeg` | 4:5 | **First drop: [date].** (If there's no date yet: **First drop: coming soon.**) |
| 2 | Type only, black background | — | **Printed to order.** / Made after you buy. Dispatched in 2–5 working days. / Ships to the UK and Ireland. |
| 3 | Type only | — | **Get first access.** / The date, price and size guide, one email, before anyone else. / Link in bio. |

**Caption:**
> How to get the Belfast Tee.
>
> Join the list (link in bio). You'll get one email with the date, the price and the size guide before the drop opens.
>
> Every tee is printed to order once you buy, then dispatched within 2–5 working days to anywhere in the UK or Ireland.

**When it launches:** change slide 1 to **Out now. £[price].**, change slide 3 to **Shop → link in bio**, and edit the caption to match. If launch is before Christmas, add the last order date for Christmas delivery once you have it from the production partner.

---

## 3. "What are you working on?" Episode 1

**Subject:** a Pure Class Fitness trainer opening the gym. Get PCF's OK to film and to show its signage, film before members arrive so no one else is in shot, and get the trainer's consent to be posted. Use whatever the real opening routine is (shutter, door or lights), not one invented for the camera.

**Outreach DM:**
> Hiya [name], this is a bit of a random one. I'm starting a short video series for MYHM called "What are you working on?" about Belfast people who put the hours in. I'd love you to be the first. It's 20 minutes while you open up one morning, you wear the tee, and I ask you a couple of questions on my phone. No script, and you see it before anything goes up. Any interest?

**Three questions** (ask them while they're working, not as a sit-down):
1. What's one part of your job nobody sees?
2. What's the first thing you do when you walk in, before anyone else gets here?
3. What are you working on right now that nobody's clapped for yet?

**Five-shot plan** (vertical 9:16, 1x lens, exposure locked, phone propped at chest height):

| # | Shot | Length | Notes |
|---|---|---|---|
| 1 | **Answer to Q1**, mid-shot, filmed as they set up | 4–6s | This opens the Reel. Use their first sentence, uncut. |
| 2 | The gym opening (shutter/door/lights) from inside, wide and locked off | 3s | Real sound. No music under this shot. |
| 3 | Hands loading the first plates, close-up | 3s | Get the sound of the plates hitting the sleeve. |
| 4 | Walking away down the gym floor, back to camera | 3s | The BELFAST print has to be sharp, so tap to focus on the back. |
| 5 | Chest close-up, wordmark in focus, then a tilt up to their face | 3s | End card in post: **What are you working on?** / MYHM |

Edit to 15–20s and add burned-in captions for all speech. Keep captions above the bottom 400px of the 1080 × 1920 frame. For the post caption, use their answer to Q1 as the first line, in their words.

---

## 4. Asset audit and a seven-day plan

### Which files to use

| File | What it shows | Use |
|---|---|---|
| `IMG_0487.jpeg` | Back flat lay on gym flooring, kettlebell, plate | ✅ Hero product shot |
| `IMG_0396.jpeg` | Back flat lay on wood, two bagged tees, sleeve mark | ✅ Launch/"arrived" shot |
| `IMG_0397.jpeg` | Front flat lay on wood | ⚠️ A shipping sticker with a QR code and order number is on the chest. Crop to the sleeve only, or reshoot with the sticker removed. |
| `IMG_0380.jpeg` | Front flat lay on grey | ⚠️ Same sticker problem. Reshoot. |
| `IMG_2026_11_12-9_02_01_7520p.m._AF6F6A19.jpeg` | Front, cable crossover, face visible | ✅ Best fit reference |
| `IMG_2026_11_12-9_02_03_2730p.m._F14220B9.jpeg` | Same angle, face cropped | ✅ Alternate |
| `IMG_2026_11_12-9_00_41_7740p.m._D8289306.jpeg` | Back view in the rack, clock at 9:00 | ✅ Back fit and story shot |
| `IMG_2026_11_12-9_00_41_2680p.m._109ACFA3.jpeg` | Near-duplicate, head turned | ✅ Use for Stories |
| `IMG_2026_11_12-9_00_51_8990p.m._53A5E638.jpeg` | Front in the rack, face motion-blurred | ❌ Too soft. Skip it. |
| `IMG_0480.jpeg` | Selfie, chest wordmark | ✅ Crop to the chest |
| `Untitled_design.png` | BELFAST artwork on white | ⚠️ The navy here doesn't match the lighter blue on the real garment. Don't use it as a product image, or the colour will be misrepresented. |
| `IMG_4643.jpeg`, `IMG_2026_02_02-10_40_39_4930p.m._F5AA4416.png`, `IMG_2026_02_02-10_44_20_1300p.m._9FCFC6CF.png` | Gothic MYHM logo hoodie and jersey | ⏸ Different product, so keep them out of the Belfast Tee launch. The two jersey shots show three shoulder stripes. Check that the base garment isn't a third-party branded item before using them. |
| `IMG_1008.jpeg` | Mirror selfie at home in the hoodie | ❌ Don't use: it shows a private home and family photos on the wall. |
| `Camera_pushing_in_on_T-shirt_12d9f83d.mp4` | 5s push-in on the back print, 720 × 1280 | ✅ Story or Reel opener. Check it frame by frame for print warping before posting. At 720p it's soft, so use it for Stories rather than feed covers. |

**Missing:** one clean front shot of the tee on a real person in daylight, with no stickers. That's a 10-minute phone photo and doesn't need a shoot.

### Seven-day plan (Wed 2 Dec – Tue 8 Dec 2026)

| Day | Feed | File and crop | Caption opener | Story follow-up |
|---|---|---|---|---|
| Wed 2 | Pin 1: Meet MYHM | As specified above | "MYHM stands for Make Your Hard Work Matter." | Slide 2 (MYHM letters) + link sticker to `#signup` |
| Thu 3 | Pin 2: The Belfast Tee | As specified above | "Belfast on the back. MYHM on the chest." | Poll: "Front or back print — which sells it?" |
| Fri 4 | Reel: the push-in video | `Camera_pushing_in…mp4`, with a still of `IMG_0487.jpeg` as the cover | "Printed in blue on black." | Reshare + link sticker |
| Sat 5 | (no feed post) | — | — | `IMG_2026_11_12-9_00_41_2680p.m._109ACFA3.jpeg` with the text "9pm. Still here." + question box: "What are you working on?" |
| Sun 6 | Pin 3: How to get yours | As specified above | "How to get the Belfast Tee." | Link sticker + "One email. That's it." |
| Mon 7 | Single image, fit | `IMG_2026_11_12-9_02_01_7520p.m._AF6F6A19.jpeg`, 4:5 | "[Name], [height], size [__]." | Size guide preview (once it exists) |
| Tue 8 | Reel: Episode 1 (if filmed) or the daylight front shot | Episode 1 or the new phone photo | Their answer to Q1 | Behind-the-scenes clip from the shoot |

Once all three posts are live, pin them in the order 3, 2, 1, so "How to get yours" sits first on the grid.

---

## 5. Reviews

**Starting point:** the Belfast Tee hasn't launched, so there are no customer reviews yet. Nothing below contains an invented quote, star rating or review count, and nothing should go live until real reviews exist. UK law (the Digital Markets, Competition and Consumers Act 2024) bans fake reviews and bans hiding that a review was incentivised. Irish law (the Consumer Rights Act 2022) requires a seller who shows reviews to say whether and how it checks they come from real buyers. Check both against your own position before launch.

### 5a. Set up reviews in Shopify (before launch)
- **App:** Judge.me (its free plan covers star ratings, review widgets and automatic review-request emails). Shopify's own Product Reviews app has been discontinued.
- **Where:** in the Shopify admin, go to Apps and install Judge.me. Then open Theme > Customise > the product template and add two Judge.me blocks: the **star rating** under the product title, and the **review widget** under the description.
- **Settings:**
  - Send the review request **10 days after fulfilment**. That allows 2–5 days' production, then delivery, then a few wears.
  - Turn on **photo reviews**.
  - Turn on the **"Verified buyer"** badge.
  - Set the widget to **hide when there are 0 reviews**, so the product page never shows an empty "No reviews yet".
  - Add custom questions so reviews answer the fit question: **Height**, **Size bought**, **How did it fit?** (Runs small / True to size / Runs large).
- **Trust line** under the widget (needed to meet the Irish rule):
  > Reviews come from verified MYHM customers after their order is delivered. We publish every review, good or bad, unless it contains abuse or personal details.

### 5b. Review-request email (Judge.me > Emails > Review request)
**Subject:** How's the Belfast Tee fitting?
> Hiya {{ first_name }},
>
> Your Belfast Tee should have had a few wears by now. How's it fitting?
>
> Your height and the size you went for helps the next person pick theirs. Since we print every tee to order, we can't swap sizes, so honest fit notes really matter.
>
> A photo is a bonus, not a must.
>
> [Leave a review →]
>
> Thanks for backing the first drop.
> MYHM — Belfast

Don't offer a discount for leaving a review. If you ever do, every incentivised review has to be clearly labelled as such.

### 5c. Early feedback (allowed before launch, if labelled)
If you give tees to the people in the shoot or to "What are you working on?" guests, you can ask for honest feedback. It can't appear as a customer review, and it must be disclosed:
- On Instagram: tag them and label the post **"Gifted"** or use the paid-partnership label.
- On the site: show it as a quote with their name and **"(gifted tee)"**, never in the star-rated review widget.

### 5d. Turning real reviews into content (after launch)
Use these once at least 5 genuine reviews exist, and get each reviewer's permission before naming them.

| Format | Build | Notes |
|---|---|---|
| **Fit notes carousel** (1080 × 1350) | One slide per review: the buyer's height, size and fit answer set large, a short quote underneath, and their photo if they gave permission | This answers "will it fit me?" better than a model shot does. Quote them word for word, with no editing beyond trimming. |
| **Story highlight "Reviews"** | Screenshots of the Judge.me reviews with surnames removed | Pin it next to the size-guide highlight. |
| **Pin 2 update** | Add a final slide with an average rating, once there are enough reviews for it to mean something | Show the real number and the count, e.g. "4.8 from 23 reviews". |

**Still needed from you:** confirm which review app you want to use (if not Judge.me), and whether any tees will be gifted before launch.
