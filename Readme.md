# 🎌 Manga Website (Can't say any further)

> *"I swear it's for the API architecture, not the content!"* - Every developer ever

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-blue?style=for-the-badge&logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Powered by Caffeine](https://img.shields.io/badge/Powered%20by-Caffeine%20%26%20Regret-brown?style=for-the-badge)](https://www.coffee.com)
[![Stack Overflow](https://img.shields.io/badge/Built%20with-Stack%20Overflow-orange?style=for-the-badge&logo=stackoverflow)](https://stackoverflow.com)
[![Rewritten Twice](https://img.shields.io/badge/Rewritten-Twice%20(So%20Far)-red?style=for-the-badge)](https://github.com)

## 📖 Table of Contents (Because I'm Organized... Sometimes)

- [What Even Is This?](#what-even-is-this)
- [Features That'll Make You Go "Wait, What?"](#features-thatll-make-you-go-wait-what)
- [Tech Stack (AKA My Resume Keywords)](#tech-stack-aka-my-resume-keywords)
- [Installation (The "It Works on My Machine" Guide)](#installation-the-it-works-on-my-machine-guide)
- [Usage (For Research Purposes Only)](#usage-for-research-purposes-only)
- [API Endpoints (RESTful and Respectful)](#api-endpoints-restful-and-respectful)
- [Project Structure (Organized Chaos)](#project-structure-organized-chaos)
- [The Journey (A Developer's Diary)](#the-journey-a-developers-diary)
- [Future Enhancements (AKA My Procrastination List)](#future-enhancements-aka-my-procrastination-list)
- [FAQ (Frequently Awkward Questions)](#faq-frequently-awkward-questions)
- [Legal Disclaimer](#legal-disclaimer)
- [Contributing](#contributing)
- [License](#license)

---

## 🤔 What Even Is This?

This is a **full-stack web application** - not just an API, but an actual working website with a gorgeous UI that you can click around in. It scrapes, parses, and serves manga content with infinite scroll, lightbox reader, and all the bells and whistles. Think of it as Netflix, but for... *research materials*.

**Wait, is this just an API?** NO! This is a complete, functional website. You open it in your browser, you see a beautiful homepage, you click stuff, things happen. It's the real deal.

**Why did I build this?**
- ✅ To learn web scraping (totally the main reason)
- ✅ To practice Flask API development
- ✅ To master Cloudflare bypass techniques
- ✅ To avoid paying for premium subscriptions
- ❌ Definitely NOT because I was bored at 3 AM

**What my mom thinks I do:** Build websites
**What my friends think I do:** Hack the mainframe
**What I actually do:** Spend 6 hours debugging why a semicolon broke everything
**What this project does:** Bypasses Cloudflare like a boss 😎

---

## 🚀 Features That'll Make You Go "Wait, What?"

### Core Features (The Stuff That Actually Works)

- 🔍 **Smart Search Engine** - Search by ID, title, tags, artists, or that one thing you can't remember
- 📚 **Infinite Scroll Homepage** - Like TikTok, but for manga (equally addictive)
- 🖼️ **Lightbox Reader** - Arrow key navigation because we're not savages
- 📥 **PDF Generator** - Downloads entire galleries as PDFs (RIP your storage)
- 🎨 **Responsive UI** - Looks good on desktop, mobile, and your smart fridge
- 🌐 **Language Flags** - English, Japanese, Chinese detection (I'm basically Google Translate now)
- 🏷️ **Tag System** - Click any tag to search (it's like Wikipedia rabbit holes, but different)
- 💾 **Single Page Downloads** - For when you only need *that one* page
- 🔄 **Recommendations** - "If you liked this, you'll love..." (I'm not judging)

### Technical Flexes (The Stuff I'm Proud Of)

- ⚡ **Cloudflare Bypass** - Using `curl_cffi` with a persistent, header-enriched session because regular requests is for quitters
- 🎯 **`extract_svelte_json()` Helper** - A dedicated function that hunts down `data-sveltekit-fetched` script tags so I don't repeat myself (I learned what DRY means!)
- 🔄 **Session Persistence** - One `tls_requests.Session()` with custom `Accept`, `Accept-Language` and `Referer` headers shared across ALL requests. 3x speed. You're welcome.
- 🧵 **Parallel Image Downloads** - `ThreadPoolExecutor(max_workers=8)` downloads all pages simultaneously. Gone are the days of sequential downloading like it's 2003.
- 🖼️ **In-Memory PDF Generation** - Zero temp files. Zero disk writes. Zero cleanup threads. Pure `io.BytesIO` sorcery. The old version wrote to disk and prayed. This one doesn't.
- 🎭 **WebP → JPEG Conversion** - Detects `.webp` images and converts them to JPEG at quality 85 before PDF compilation (because img2pdf has opinions)
- 🔧 **URL Reconstruction** - Handles malformed URLs with multiple `galleries/` path segments (edge cases are my nemesis)
- 🏷️ **Tag ID Language Detection** - `language_from_tag_ids()` maps tag IDs (12227=english, 29963=chinese) directly from the API payload. No more CSS class guessing.
- 📡 **Recommendations from API** - Related titles now come straight from `gallery_data["related"]` instead of BeautifulSoup scraping. Faster, cleaner, less likely to break.
- 🔗 **Deep Linking** - Shareable URLs with query params (SEO-friendly... kinda)

---

## 🛠️ Tech Stack (AKA My Resume Keywords)

### Backend (Where the Magic Happens)
```python
Flask               # Because Django is overkill for this
curl_cffi           # The Cloudflare slayer
Pillow              # Image manipulation sorcery (now handles WebP too)
img2pdf             # PDF black magic
ThreadPoolExecutor  # Parallel downloads, because waiting is for the weak
io.BytesIO          # In-memory everything, no temp files, no regrets
```

### What Got Fired in the Rewrite
```python
BeautifulSoup4  # RIP. You served well. The API gives us everything now.
os / shutil     # No more temp folders. We live in RAM now.
threading       # Gone. ThreadPoolExecutor does it better.
time.sleep()    # Deleted. No more sleeping in production. (Finally.)
itertools       # Was imported. Never used. Quietly removed. We don't talk about it.
```

### Frontend (Where I Pretend to Be a Designer)
```javascript
Vanilla JS     # No frameworks, we die like real men
Tailwind CSS   # Because I can't design to save my life
HTML5          # The OG
```

### DevOps (It Runs on My Laptop)
```bash
Gunicorn       # Production-ready (allegedly)
Flask-CORS     # Because browsers are paranoid
Python 3.x     # The only language that matters
```

---

## 📦 Installation (The "It Works on My Machine" Guide)

### Prerequisites (Things You Should Already Have)

- Python 3.8+ (If you're still on Python 2, we need to talk)
- pip (Python's package manager, not the British insult)
- A sense of humor (Non-negotiable)
- Coffee (Optional but highly recommended)

### Step 1: Clone This Bad Boy

```bash
git clone https://github.com/indiser/hmanga.git
cd hmanga
```

*"Why is it taking so long?"* - You, probably
*"Because your internet is from 2005"* - Git, definitely

### Step 2: Create a Virtual Environment (Isolation is Key)

```bash
python -m venv venv

# On Windows (Because you're probably on Windows)
venv\Scripts\activate

# On Mac/Linux (Look at you, fancy pants)
source venv/bin/activate
```

**Pro Tip:** If you forget to activate the venv, you'll install packages globally and your future self will hate you. Don't be that person.

### Step 3: Install Dependencies (Pray to the Pip Gods)

```bash
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed flask-2.x.x ...
```

**Actual output:**
```
ERROR: Could not find a version that satisfies...
*5 hours of Stack Overflow later*
Successfully installed flask-2.x.x ...
```

### Step 4: Run the Server (Moment of Truth)

```bash
python app.py
```

**If you see:**
```
* Running on http://127.0.0.1:5000
```
🎉 **Congratulations!** You can follow instructions!

**If you see:**
```
ModuleNotFoundError: No module named 'flask'
```
😭 You forgot Step 3, didn't you?

### Step 5: Open Your Browser

Navigate to `http://localhost:5000` and witness the glory.

**Important:** This opens an actual WEBSITE, not just API endpoints. You'll see:
- A beautiful dark-themed homepage with infinite scroll
- A search bar that actually works
- Clickable manga cards with cover images and language flags
- A full lightbox reader with keyboard navigation
- Download buttons that generate PDFs entirely in memory (no temp files, we're civilized now)

It's not just JSON responses - it's a real, functional web app that your grandma could use (but probably shouldn't).

---

## 🎮 Usage (For Research Purposes Only)

### Using the Website (Yes, It's an Actual Website!)

**Homepage:**
- Open `http://localhost:5000` in your browser
- Scroll through the latest 24 uploads (infinite scroll baby!)
- Click any manga card to view details
- Click "Load More" to... load more (shocking, I know)

**Search Bar:**
1. **By ID:** Type `177013` (if you know, you know 💀)
2. **By Title:** Type any title or partial title
3. **By Tags:** Type `tag:"vanilla"` (the wholesome route)

### Advanced Search Queries

```
artist:"shadman"           # Find by artist
parody:"naruto"            # Find parodies
character:"hinata"         # Find specific characters
language:"english"         # Filter by language
tag:"wholesome" -tag:"ntr" # Wholesome content only (the good ending)
```

### Keyboard Shortcuts (Because Mice Are Overrated)

**In the Lightbox Reader:**
- `→` Next page
- `←` Previous page
- `Esc` Close reader (for when your mom walks in)
- Click "Download Page" for single page PNG
- Click "Download PDF" for the whole thing (it's fast now, 8 parallel workers 💪)

**General:**
- `Alt+F4` Close everything (nuclear option)
- `Ctrl+W` Close tab (slightly less nuclear)

---

## 🌐 API Endpoints (RESTful and Respectful)

**Note:** While this is a full website, it also has a RESTful API backend. You can use these endpoints directly if you want to build your own frontend (but why would you? Mine is beautiful).

### `GET /api?manga_id={id}`
Fetches complete manga metadata. Now powered by `extract_svelte_json()` - a reusable helper that survived the Great Deprecation and will probably outlive us all.

**Response:**
```json
{
  "id": 177013,
  "title": "Emergence",
  "date": "2016-09-13",
  "parodies": [], "characters": [], "groups": [],
  "categories": ["doujinshi"],
  "language": ["japanese"],
  "favorites": 50000,
  "tags": ["depression", "life_choices", "regret"],
  "artists": ["shindo_l"],
  "num_pages": 225,
  "media_id": "...",
  "page_urls": ["https://i.nhentai.net/..."],
  "recommendations": [
    {
      "id": 123456,
      "title": "Something Wholesome",
      "thumbnail_image": "https://t4.nhentai.net/...",
      "language": "english"
    }
  ],
  "cover_image": "https://t4.nhentai.net/..."
}
```

**Fun Fact:** Recommendations now come from `gallery_data["related"]` in the API payload instead of BeautifulSoup scraping. They also include language now. Glow up. ✨

### `GET /api/search?q={query}&page={page}`
Searches the entire database. Now uses `urllib.parse.quote_plus` for proper URL encoding because spaces in queries used to cause... problems.

**Example:**
```bash
curl "http://localhost:5000/api/search?q=vanilla&page=1"
```

### `GET /api/homepage?page={page}`
Loads the discovery feed. Now returns **24 items** per page (up from 18, you're welcome).

### `GET /api/download?manga_id={id}`
Generates and downloads a PDF. Now uses `ThreadPoolExecutor(max_workers=8)` for parallel downloads and pure `io.BytesIO` - no temp folders, no disk writes, no cleanup threads. It's fast now. Like, actually fast.

**Warning:** Still slow for 200+ page galleries. But like, less slow. Progress!

### `GET /api/download_page?url={url}&filename={name}`
Downloads a single page as PNG. Sanitizes filenames so you can't accidentally name your file `../../../etc/passwd.png`. You're welcome, security researchers.

---

## 📁 Project Structure (Organized Chaos)

```
nhentai-website/
│
├── app.py                 # The brain (clean rewrite, ~200 lines, no spaghetti*)
├── requirements.txt       # Dependency hell manifest
├── README.md              # You are here (congrats on reading this far)
│
└── templates/
    └── index.html         # The face (1000+ lines of HTML/JS/CSS)
```

*\*Okay maybe a little spaghetti. It's al dente.*

**What I planned:**
```
├── models/
├── controllers/
├── services/
├── utils/
└── tests/
```

**What I actually did:**
```
├── app.py      # Everything lives here, but cleaner this time. I promise.
└── index.html  # And here
```

*"I'll refactor it later"* - Lies I tell myself (but the rewrite was basically a refactor, so... growth?)

---

## 🎢 The Journey (A Developer's Diary)

### Day 1: "This Will Be Easy"
- Started with basic Flask app
- "I'll just use requests library"
- Cloudflare: "lol no"

### Day 2: "Why Is Nothing Working?"
- Discovered Cloudflare protection
- Googled "bypass cloudflare python"
- Found `curl_cffi`
- Felt like a hacker

### Day 3: "The PDF Generator Saga"
- img2pdf hates PNG with alpha channels
- Spent 4 hours debugging transparency
- Solution: `img.convert("RGB")`
- Cried in RGB

### Day 4: "UI/UX Nightmare"
- Tried to design from scratch
- Gave up after 30 minutes
- Installed Tailwind CSS
- Suddenly I'm a designer

### Day 5: "The Thumbnail Optimization"
- Homepage loading 18 full images
- Users: "Why is this so slow?"
- Me: "Oh right, bandwidth exists"
- Implemented thumbnail URLs
- Users: "Wow, so fast!"

### Day 6: "The Language Detection Incident"
- Hardcoded tag IDs for languages (12227, 29963, 6346)
- Worked 90% of the time
- The other 10%: chaos
- Site changed their HTML structure
- Everything broke overnight
- Rewrote detection using CSS classes
- Added title parsing fallback
- Now works 99% of the time
- The other 1%: still chaos

### Day 7: "The Great Deprecation of 2024"
- Woke up, site updated to SvelteKit
- My regex: "I don't feel so good Mr. Stark"
- `window._gallery` JSON parsing: DEAD
- Spent 6 hours reverse engineering new structure
- Found `data-sveltekit-fetched` script tags
- Rewrote entire parsing logic
- Now extracts JSON from Svelte wrappers
- Felt like an archaeologist

### Day 8: "The Grand Rewrite (This Time It's Personal)"
- Stared at the old code for 10 minutes
- Decided it was unsalvageable
- Deleted BeautifulSoup entirely (it was holding me back)
- Extracted `extract_svelte_json()` as a reusable helper (DRY principle, look it up past me)
- Replaced sequential downloads with `ThreadPoolExecutor(max_workers=8)`
- Eliminated ALL temp files - PDF now lives in `io.BytesIO` and dies in `io.BytesIO`
- Killed the `time.sleep(2)` cleanup thread (it was embarrassing)
- Added proper session headers: `Accept`, `Accept-Language`, `Referer`
- Added WebP → JPEG conversion at quality 85 (because the site serves WebP now)
- Recommendations now pulled from `gallery_data["related"]` with language included
- Language detection moved back to tag IDs via `language_from_tag_ids()` (the API gives us this now)
- Homepage bumped to 24 items (18 was leaving 6 items on the table)
- Search now uses `urllib.parse.quote_plus` (special characters were breaking everything)
- Removed: `os`, `shutil`, `threading`, `time`, `BeautifulSoup`, `itertools` (the dead weight)
- Code went from "spaghetti" to "al dente"
- Felt like a senior developer for approximately 4 hours

### Day 9: "The URL Reconstruction Bug"
- Download page endpoint breaking randomly
- URLs with multiple "galleries/" strings
- Spent 2 hours debugging
- Solution: Split on "galleries/" and reconstruct with only the last segment
- Added `if len(parts) > 2` check
- Bug fixed. Questioned why URLs are like this. Got no answers.

### Day 10: "Deployment Hell (Again)"
- "It works on my machine"
- Tried to deploy
- Everything broke
- Added Gunicorn
- Still broke
- Fixed it
- Deployed successfully
- Just kidding. Programmers never give up. [Live Demo](https://hentai-manga.onrender.com)


---

## 🔮 Future Enhancements (AKA My Procrastination List)

### Features I'll "Definitely" Add (Narrator: He Won't)

#### 🎯 High Priority (Translation: Maybe Someday)

- **🗄️ Database Integration**
  - *Current Status:* Everything lives in memory like it's 1995
  - *Plan:* Add PostgreSQL or MongoDB
  - *Reality:* "But it works fine without it..."
  - *Why I Need It:* To cache results and stop hammering the API
  - *Why I Won't Do It:* Because the persistent session already made it 3x faster
  - *ETA:* When I run out of RAM (so, never)

- **🔐 User Authentication**
  - *Current Status:* Everyone is admin (democracy!)
  - *Plan:* JWT tokens, OAuth, the whole nine yards
  - *Reality:* "Do I really need to track who downloads what?"
  - *ETA:* When my mom asks for a login

- **⚡ Redis Caching**
  - *Current Status:* Hitting the API like it owes me money
  - *Plan:* Cache everything, be smart about it
  - *Reality:* "The persistent session is fast enough... right?"
  - *ETA:* After the first 429 Too Many Requests incident

- **🧪 Unit Tests**
  - *Current Status:* "It works on my machine" IS the test
  - *Plan:* 80% code coverage, pytest, the works
  - *Reality:* "Testing is for people who make mistakes"
  - *ETA:* After the first production bug (so, tomorrow)

#### 🌟 Medium Priority (Translation: Probably Never)

- **🌙 Dark/Light Mode Toggle**
  - Because apparently dark mode isn't dark enough for some people
  - Will add 47 shades of gray
  - ETA: When someone complains about eye strain

- **📊 Analytics Dashboard**
  - Track what people search for (for science)
  - Realize everyone searches the same 5 things
  - Question humanity
  - ETA: When I want to feel like a data scientist

- **🔔 Notification System**
  - "New upload in your favorite tag!"
  - Realize I'm building a social network
  - Have an existential crisis
  - ETA: Never, I have enough notifications in my life

- **💬 Comment System**
  - Let users leave reviews
  - Immediately regret it
  - Spend 90% of time moderating
  - ETA: When I hate myself

#### 🎨 Low Priority (Translation: In Another Universe)

- **🤖 AI-Powered Recommendations**
  - Train a neural network on user behavior
  - Realize I need a PhD for this
  - Use a random number generator instead
  - Call it "AI-powered"
  - ETA: When AI becomes sentient and does it for me

- **📱 Native Mobile App**
  - React Native? Flutter? SwiftUI?
  - Spend 6 months deciding
  - Realize the mobile web works fine
  - Add `<meta name="viewport">` and call it a day
  - ETA: When I learn mobile development (so, 2050)

- **🎮 Gamification**
  - Achievement badges for reading
  - Leaderboards for... something
  - Realize I'm not building Duolingo
  - ETA: April 1st (as a joke)

- **🌍 Multi-Language Support**
  - i18n for the UI
  - Translations for 47 languages
  - Realize 99% of users speak English
  - ETA: When I'm fluent in 47 languages

---

### 🐛 Known Issues (That I'm Choosing to Ignore)

- **The PDF download is slower than my grandma's internet**
  - *Solution:* Make better life choices
  - *Actual Solution:* Implement async processing with Celery
  - *My Solution:* `ThreadPoolExecutor(max_workers=8)` - now it's only slower than my grandpa's internet
  - *Update:* Genuinely faster now. 8 parallel workers. I'm not a monster.

- **No error handling for when the source site is down**
  - *Current Behavior:* App explodes spectacularly
  - *Planned Fix:* Graceful error messages
  - *Actual Fix:* Added 404, 429, and generic error handling (I'm growing as a person)

- **Memory leaks somewhere (probably)**
  - *Evidence:* My laptop sounds like a jet engine
  - *Investigation Status:* Pending
  - *Workaround:* Restart the server daily
  - *Real Solution:* Buy more RAM
  - *Update:* Removed all temp file I/O, so at least the disk isn't leaking

- **The code needs refactoring**
  - *Current State:* Al dente (it was spaghetti, we had a rewrite)
  - *Plan:* Clean architecture, SOLID principles
  - *Reality:* "If it ain't broke, don't fix it"
  - *Counter-argument:* "But it WAS broke"
  - *Response:* "And I fixed it. Twice. Leave me alone."

---

### 💡 Ideas From 3 AM Me (Probably Bad)

- Blockchain integration (for some reason)
- NFT support (because why not make it worse)
- Cryptocurrency mining in the background (kidding... unless?)
- VR reader mode (for the future)
- Integration with smart home devices ("Alexa, read me manga")
- Smell-o-vision support (technology isn't there yet)
- Time travel feature (still debugging)
- WebSocket live updates when new content drops (become a notification addict)
- Machine learning to predict what you'll search next (Big Brother is watching)
- Browser extension that auto-opens in incognito (the hero we need)

---

### 🎯 Realistic Roadmap

**Q1 2024:** Fix that one annoying bug
**Q2 2024:** Add the feature I promised
**Q3 2024:** Site deprecates API, everything breaks
**Q4 2024:** Rewrite entire parsing logic (first rewrite)
**Q1 2025:** Grand Rewrite - kill BeautifulSoup, add ThreadPoolExecutor, go full in-memory (you are here)
**Q2 2025:** "I should really update the dependencies"
**Q3 2025:** Update dependencies, everything breaks again
**Q4 2025:** Revert to old dependencies
**Q1 2026:** Site changes structure again, cry in regex
**Q2 2026:** Rewrite parsing logic for the third time
**Q3 2026:** Consider career change to farming

---

### 📝 Contributing to Future Enhancements

Want to implement any of these features? Please do! I'll be here, cheering you on from the sidelines while I:
- Start 5 new projects
- Learn a new framework
- Rewrite my portfolio for the 47th time
- Question my career choices
- Browse memes on Reddit

**Seriously though,** PRs are welcome. I promise to review them faster than I implement my own features (low bar, I know).

---

## ❓ FAQ (Frequently Awkward Questions)

### Q: Is this legal?
**A:** It's a web scraper. It's like a browser, but automated. You tell me. (Consult a lawyer, not a README)

### Q: Why did you build this?
**A:** For my portfolio. And science. Mostly science.

### Q: Can I use this for commercial purposes?
**A:** Sure, if you want to explain to investors why your startup is a manga scraper.

### Q: Will this get me hired?
**A:** It demonstrates:
- Web scraping expertise ✅
- API development ✅
- Frontend skills ✅
- Parallel programming ✅
- In-memory I/O optimization ✅
- Problem-solving ✅
- Surviving deprecations ✅
- Questionable decision-making ✅

So... probably?

### Q: Why is the download so slow?
**A:** It's NOT slow anymore. 8 parallel workers. In-memory PDF. No disk I/O. You're welcome. (It's still slow for 200+ page galleries. But like, respectably slow.)

### Q: Can you add [feature]?
**A:** Sure! Submit a PR. I'll review it in 3-5 business years.

### Q: Why is the code so clean now?
**A:** I had a rewrite. It was therapeutic. Like Marie Kondo but for Python files. BeautifulSoup did not spark joy.

### Q: Why did you rewrite everything?
**A:** The site migrated to SvelteKit, deprecated their old structure, AND started serving WebP images. My code went from "working perfectly" to "completely broken" overnight. Welcome to web scraping.

### Q: What happened to BeautifulSoup?
**A:** Retired with honors. The SvelteKit API gives us everything we need as clean JSON now. BeautifulSoup was doing the work of a surgeon with a butter knife. We upgraded to a scalpel.

### Q: What happened to the temp files?
**A:** Gone. Deleted. Banished. The PDF now lives entirely in `io.BytesIO`. No temp folders, no cleanup threads, no `time.sleep(2)` prayers. We live in RAM now like civilized people.

### Q: Why use tag IDs for language detection now?
**A:** The API payload includes `tag_ids` directly. `language_from_tag_ids()` maps them instantly. No CSS class parsing, no title string matching, no fallback chain of shame. Clean data in, clean answer out.

### Q: What's with all the comments in the code?
**A:** Future me needs to understand what past me was thinking. Spoiler: He still won't.

---

## ⚖️ Legal Disclaimer

This project is for **educational purposes only**. I am not responsible for:

- ❌ How you use this code
- ❌ Any legal issues you encounter
- ❌ Your browser history
- ❌ Your therapist bills
- ❌ Your hard drive running out of space
- ❌ Explaining this to your significant other
- ❌ Your productivity loss
- ❌ Your sleep schedule

**Use responsibly.** Or don't. I'm a README, not a cop.

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request
6. Wait for me to review it (ETA: 2-3 business eternities)

**Contribution Guidelines:**
- Write clean code (cleaner than mine, at least)
- Add comments (unlike me)
- Test your changes (I should do this too)
- Don't break existing features (please)

---

## 📜 License

This project is licensed under the **"Don't Sue Me" License**.

More formally: MIT License (because I'm not a monster)

```
MIT License

Copyright (c) 2026 indiser

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software...

(You know the rest. It's MIT. It's chill.)
```

---

## 🎯 Final Thoughts

If you've read this far, you either:

1. Are genuinely interested in the project ✨
2. Are a recruiter doing due diligence 👔
3. Have way too much free time ⏰
4. Are me, from the future, wondering what I was thinking 🤔

**To recruiters:** Yes, I can code. Yes, I rewrote it when it broke. Yes, I removed the bad parts. Yes, I'm available for hire. No, I won't build this for your company.

**To developers:** Feel free to steal this code. I stole half of it from Stack Overflow anyway. Just know that web scraping code has a shelf life shorter than milk.

**To future me:** When this breaks again (and it will), check if they changed the SvelteKit data URL prefix. It's probably `/api/v3/` now. Good luck.

**To my mom:** This is a book cataloging system. Don't Google it.

---

## 🙏 Acknowledgments

- **Stack Overflow** - For raising me
- **ChatGPT** - For being my rubber duck
- **Coffee** - For existing (especially during the rewrite. Both rewrites.)
- **My Keyboard** - For surviving my rage (and two rewrites)
- **Cloudflare** - For making me a better developer (by force)
- **SvelteKit** - For teaching me that nothing lasts forever
- **BeautifulSoup** - For your service. You are retired, not forgotten.
- **`io.BytesIO`** - The unsung hero of this entire rewrite
- **The nHentai Devs** - For keeping me employed with constant breaking changes
- **Regex** - For being both my best friend and worst enemy
- **You** - For reading this entire README (seriously, thank you)

---

## 📞 Contact

- **Email:** [indiser01@gmail.com]
- **GitHub:** [https://github.com/indiser]
- **Therapy Hotline:** 1-800-WHY-DID-I-REWRITE-THIS-TWICE

---

<div align="center">

### ⭐ If this made you laugh, give it a star!

### 🍕 If this got you hired, buy me a pizza!

**Made with ❤️, ☕, and two complete rewrites**

*"It's not a bug, it's a deprecated feature"* - Me, definitely

</div>

---

## 🎪 Bonus: Easter Eggs

- The old code imported `json` twice, `request` twice, and `itertools` never. All gone in the rewrite. We don't talk about it.
- `extract_svelte_json()` is a proper helper function now. Past me would be proud. Past me also wrote `time.sleep(2)` in production, so the bar was low.
- The session has a `Referer: https://nhentai.net/` header. We are pretending to be a polite browser. We are not a polite browser.
- `ThreadPoolExecutor(max_workers=8)` - I picked 8 because it felt right. Not benchmarked. Vibes-based engineering.
- The PDF cleanup thread that waited 2 seconds and then deleted the file? Gone. The file never touches disk now. The thread died so `io.BytesIO` could live.
- `language_from_tag_ids()` returns `"japanese"` as the default fallback. Because statistically, it's probably Japanese.
- The search endpoint uses `urllib.parse.quote_plus` now. Before that, spaces in queries were... a journey.
- There's still a `# import requests` comment at the top of the old version. A memorial. A warning.
- The cover image now comes from `gallery_data["cover"]["path"]` via the API. Before, we were scraping a `data-src` attribute off a `div#cover img`. We have evolved.

---

**P.S.** If you're a recruiter and you've read this entire README, I'm already impressed. Let's talk. I promise my actual work is more professional than this. The rewrite proves it.

**P.P.S.** If you're NOT a recruiter and you've read this entire README, you should be a code reviewer. You have the patience of a saint and the curiosity of a developer at 3 AM.

**P.P.P.S.** There is no P.P.P.S. I just wanted to see if you're still reading. You are. You read through TWO rewrites worth of content. Wow. Okay. Bye now. 👋
