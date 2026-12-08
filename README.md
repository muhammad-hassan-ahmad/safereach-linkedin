# SafeReach: LinkedIn Safe Automation for AI Agents

**SafeReach is a free, open-source Agent Skill that makes Claude Code (and other AI agents) run your LinkedIn outreach safely.** It handles:
- personalised connection requests, DMs and comments
- cold email
- follow-ups and replies, with call booking
- company page posts, with matching images and group shares
- a daily report email

All of it runs at a human pace, inside hard anti-ban limits, in the browser where you are already logged in.

> Grow on LinkedIn on autopilot, without getting your account restricted.

<p align="center"><a href="docs/promo.mp4"><img src="docs/promo.gif" alt="SafeReach LinkedIn safe automation skill demo video" width="720"></a><br><sub>▶ <a href="docs/promo.mp4">Watch the 18-second video (MP4, with sound)</a></sub></p>


[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE) ![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-blue) ![Claude Code](https://img.shields.io/badge/Claude%20Code-ready-orange)

## Install

```bash
# Any agent that supports Agent Skills (Claude Code, Codex, Cursor, …)
npx skills add muhammad-hassan-ahmad/safereach-linkedin

# Or manually, for Claude Code
git clone https://github.com/muhammad-hassan-ahmad/safereach-linkedin.git ~/.claude/skills/safereach-linkedin
```

Then ask your agent something like this:

> *"Set up SafeReach for my agency. I sell AI automation to cleaning and dental businesses in the UK and Canada."*

It asks a few setup questions (offer, targets, working hours, `review` or `auto` mode) and creates a `safereach/` workspace with your config, leads tracker, message playbook and content plan.

## What it does

| Feature | How it stays safe |
|---|---|
| **Prospecting:** finds founders who posted recently in your niches and countries, warm leads first (profile viewers, commenters) | Max 30 pages a day. Research happens on their website, not by browsing 100 profiles. |
| **Connection requests with personalised notes:** comment first, then connect | **5 a day and 25 a week** to start. Pending invites stay under 50, and old ones are withdrawn at 14 days. |
| **DMs and follow-ups:** a Hook → Ask → Show → Easy-reply formula with a 12-point pre-send checklist | 10 DMs a day. Every message is written fresh, never copy-pasted. |
| **Cold email (Gmail):** sent in the prospect's local morning, with an opt-out line | Public business addresses only. "No thanks" is final. |
| **Replies:** classifies them (hot, question, not now, no), answers the safe ones, escalates price and scope questions to you | Never invents prices, dates or results. |
| **Call booking:** offers slots in the prospect's timezone, inside your call window | Calendar check; max calls per day. |
| **Company page:** 4 posts a week on random weekdays, at the best-tested time, with an on-topic image, hashtags, and the first comment as the page | No links in the body, free-licence images only. |
| **Group sharing:** a fresh intro for each group, value posts only | 2 groups per post, each group at most once every 14 days. |
| **Engagement comments** on founders' growth posts, which turn into warm invites | ≤10 a day, ≤3 an hour. |
| **Daily report and instant alerts** (🔥 hot reply, ✋ needs you, 📅 call booked, 🛑 paused) | You always know what was sent. |
| **Self-improving messages:** A/B tests notes, DMs and subjects every Friday | It needs 20+ sends before judging. The honesty rules and caps are locked. |

### The safety model
1. **It uses your real browser session.** No password, no cookies, no headless second login, no scraping, no extensions.
2. **It has low, ramped volume.** New accounts get a 3-week warm-up. Volume only rises after 4 weeks with a ≥40% accept rate.
3. **It paces like a human.** One person per run, random gaps and skips, and only inside your working hours.
4. **It has quality brakes.** New invites pause if the accept rate drops below 30%. No identical messages are sent.
5. **It stops hard.** On any CAPTCHA, "unusual activity", invite-limit or ID-check screen, it stops all LinkedIn work for 7 days and alerts you.
6. **It has a review mode.** The default is `review`: the agent drafts and you approve each send. Switch to `auto` when you trust it.

## Requirements
- An AI agent that supports Agent Skills, such as **Claude Code**.
- A browser tool the agent can drive, **logged into LinkedIn by you**. Examples: Claude in Chrome, Playwright MCP with a persistent profile, the T3 Code preview browser.
- Optional: Gmail (email and reports), Google Calendar (booking), a scheduler (the autopilot).

## FAQ

**Is LinkedIn automation safe? Will my account get banned?**
Accounts get restricted mainly for volume spikes, low accept rates, identical messages and robotic timing. SafeReach is built around preventing all four: low caps, a warm-up, an accept-rate brake, fresh writing and human pacing. It also stops hard at the first warning. That lowers the risk a lot, but no tool can honestly promise zero risk. LinkedIn's User Agreement restricts automated activity, so use `review` mode if you want a human to approve every send.

**How many LinkedIn connection requests per day are safe?**
SafeReach starts at **5 a day and 25 a week**, with notes. It goes up to 10 a day and 50 a week only after 4 weeks with an accept rate of 40% or more.

**How is it different from LinkedIn automation tools like Expandi, Dux-Soup, Waalaxy or Linked Helper?**
Those are browser extensions or cloud services that act for you, often in bulk. SafeReach is an **instruction set for your own AI agent**, working in your own logged-in browser, one person at a time. Every message is researched and written for that one person. It is free and open source, and your data stays in your own files.

**Does it work with a free LinkedIn account?**
Yes. Premium or Sales Navigator adds Open Profile DMs and up to 3 InMails a day.

**Does it need my LinkedIn password or API keys?**
No. You log in yourself in the browser the agent uses. It never asks for or stores credentials.

**Can it do cold email too?**
Yes. It uses the same formula, with ≤80-word emails sent at the prospect's local morning through Gmail, follow-ups in the same thread, and an opt-out line in every email.

**Which AI agents does it work with?**
Any agent that loads `SKILL.md` Agent Skills and can drive a browser. It was built and tested with **Claude Code**.

## Files
```
SKILL.md                    agent instructions + hard rules
references/safety.md        caps, pacing, warm-up, stop rules, pre-action check
references/outreach.md      prospecting, message formula, checklist, email, comments, A/B
references/replies.md       reply handling and call booking
references/company-page.md  page posts, images, hashtags, group sharing
references/reporting.md     daily report and alerts
templates/                  config, leads tracker, playbook, content plan
```

## Security
This repository is protected:
- every change needs the code owner's review
- force pushes and deletions are blocked
- every push runs a guard that rejects hidden or auto-running code
- secret scanning and push protection are on

The skill contains only Markdown instructions and no executable code. See [SECURITY.md](SECURITY.md) for how to report a vulnerability.

## Author
Built by **[Muhammad Hassan](https://github.com/muhammad-hassan-ahmad)**, founder of **[Innovator Solution](https://innovatorsolution.com)**, which builds AI agents and automation for businesses. It is the system he uses for his own outreach. Also by him: [ScriptReel](https://github.com/muhammad-hassan-ahmad/scriptreel), which makes launch videos from a script.

MIT licensed. ⭐ Star the repo if it helps you grow.
