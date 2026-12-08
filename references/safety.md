# Safety limits (these override everything)

LinkedIn restricts accounts mostly for **volume spikes, low acceptance rates, identical messages and machine-like timing**. Every rule below targets one of these four.

## Daily and weekly caps

| Action | Free account | Premium / Sales Nav | Notes |
|---|---|---|---|
| Connection requests | **5/day, 25/rolling 7 days** | same to start | Raise to 10/day and 50/week only after **4 weeks** with an accept rate of **≥40%**. Never go above 15/day or 80/week. |
| Pending invites | keep **< 50** | < 50 | Withdraw anything pending 14+ days, max 8 per session. |
| DMs to 1st-degree connections | 10/day | 10/day | Includes follow-ups. |
| InMail / Open Profile DMs | none | ≤3/day | Strong prospects only; keep 20% of the credits unused. |
| Comments | ≤10/day, ≤45/week | same | ≤3 per hour; 1 per person per 7 days. |
| Company page posts | ≤1/day, 4/week | same | Random weekdays. |
| Group shares | ≤2 per post, 4/week | same | Each group ≤1 per 14 days. |
| **All LinkedIn actions together** | **≤25/day** | ≤25/day | Comments + invites + DMs + posts + shares. |
| Pages the agent opens | ≤30/day | ≤30/day | Profile views count. Don't "research" by browsing 100 profiles. |

The current numbers are kept in the **Safety counters** block of `leads-tracker.md`. Update it after every action.

## Pacing (look human)
- Act only inside the **action window** from `config.md` (for example Mon–Fri 10:00–18:00, the user's own hours). Never act at night or at weekends.
- Do **one person per run**, with runs about every 45 min and a random skip about 1 time in 4. Don't burst.
- Leave random pauses of 5–20 s between clicks, and 30–90 s between a comment and the connection request to the same person.
- Vary the daily volume: pick a random N of 2–5 new prospects a day, not the cap every day.
- Read before acting: open the person's recent post or profile and spend a few seconds there. Every message references something real.

## Warm-up (new or quiet accounts)
- Week 1: max 2–3 invites/day, mostly comments.
- Week 2: 3–4 a day.
- Week 3 onwards: the normal caps.

Have a complete profile (photo, headline, About) before starting.

## Quality gates
- **Accept-rate brake:**
  - After 15+ requests, if the accept rate is **< 30%**, pause new requests.
  - Fix the targeting and the notes (see `outreach.md`), then resume at 3/day.
- **Reply-rate check:** if 20+ DMs get 0 replies, change the message variant before sending more.
- No identical text, ever. If two drafts are more than 70% alike, rewrite one.

## 🛑 Stop rules
Stop **all** LinkedIn work for **7 days** and email the user `🛑 LinkedIn paused: <what you saw>` on any of these:
- CAPTCHA, "verify it's you" or an ID check.
- "Unusual activity", "You've reached the weekly invitation limit", or any restriction notice.
- A sudden logout, or a forced password reset.
- Messages failing to send repeatedly.

After the pause, restart at half the caps for a week.

## Before every action (checklist; skip the action if any line fails)
1. The time is inside the action window.
2. No 🛑 stop is active.
3. Today's and this week's counters for this action type are below their caps, and total actions today are < 25.
4. This person has not said no or unsubscribed, and has not been contacted on this channel within its follow-up gap.
5. The text is fresh, passes the pre-send checklist (`outreach.md`), and is not a copy of an earlier message.
6. `mode` is `auto`, or the user has approved this draft (`review` mode).

## Never
- Scraping, bulk-exporting connections, browser extensions, or "LinkedIn automation" SaaS tools.
- A second login, headless sessions, exported cookies, or proxies.
- Auto-endorsing, auto-liking in bulk, engagement pods, or fake accounts.
- Sending connection requests without a note, while the account has notes available.
