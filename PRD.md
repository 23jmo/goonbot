# GoonBot Product Requirements Document

## Executive Summary

GoonBot is an autonomous AI agent that daily discovers trending topics, generates novel project ideas, implements them as working code, deploys them to production, and promotes them on social media—completely automatically.

## Vision

Create a self-operating system that ships a new AI-powered project every day, building a portfolio of creative applications while maximizing social media reach and engagement.

## Core Workflow

```
Daily at 6:00 AM PT:
1. Scrape trending topics from social platforms
2. Generate novel project idea based on trends
3. Generate complete, working code for the project
4. Deploy to production hosting
5. Create GitHub repository with code
6. Generate engaging social media posts
7. Post to Twitter and LinkedIn
8. Log results and metrics
```

## Technical Architecture

### 1. Trend Discovery Module

**Data Sources (All Free):**
- Hacker News API (https://github.com/HackerNews/API)
- Reddit API (free tier, 100 requests/minute)
- GitHub Trending (web scraping via BeautifulSoup)
- Product Hunt RSS feeds
- Dev.to API (free, no auth required)

**Implementation:**
- Aggregate trending topics from multiple sources
- Extract keywords and themes using GPT-4
- Score topics by recency, engagement, and novelty
- Select top 3-5 trends for idea generation

**Output:** JSON object with trending topics and metadata

```json
{
  "trends": [
    {
      "topic": "AI agents for code review",
      "source": "hackernews",
      "score": 450,
      "url": "..."
    }
  ],
  "keywords": ["AI agents", "automation", "code review"]
}
```

### 2. Idea Generation Module

**LLM Provider:** OpenAI GPT-4 (using existing API key)

**Prompt Strategy:**
```
Given these trending topics: {trends}

Generate a unique, buildable project idea that:
1. Combines 2-3 of these trends in a novel way
2. Can be built as a single-page web app or Python CLI tool
3. Solves a real problem for developers or creators
4. Can be implemented in <500 lines of code
5. Has viral potential on social media

Output format:
- Project Name (catchy, memorable)
- One-line description
- Tech stack (HTML/CSS/JS or Python)
- Core features (3-5 bullet points)
- Target audience
- Viral hook (why people will share this)
```

**Output:** Structured project specification

### 3. Code Generation Module

**LLM Provider:** OpenAI GPT-4 (multi-turn conversation)

**Generation Strategy:**
- Turn 1: Generate project architecture and file structure
- Turn 2: Generate HTML/CSS/JavaScript OR Python code
- Turn 3: Generate README.md with setup instructions
- Turn 4: Review and fix any obvious bugs

**Project Types:**
1. **Web Apps** (70% of projects)
   - Single HTML file with embedded CSS/JS
   - No build process required
   - Deployable to GitHub Pages or Vercel

2. **Python CLI Tools** (30% of projects)
   - Single .py file or simple package
   - Requirements.txt for dependencies
   - Can be run via `python main.py`

**Quality Checks:**
- Code must be self-contained
- No external API keys required (unless user provides them)
- Includes error handling
- Has clear usage instructions

### 4. Deployment Module

**Free Hosting Options:**

**For Web Apps:**
- **Primary:** GitHub Pages (free, custom domain support)
- **Fallback:** Vercel (free tier, 100 GB bandwidth)
- **Fallback 2:** Netlify (free tier, 100 GB bandwidth)

**For Python Tools:**
- **GitHub Releases** (downloadable executables)
- **PyPI** (if package-worthy)
- **Repl.it** (free tier, can run Python)

**Deployment Process:**
1. Create project directory
2. Generate all code files
3. Initialize git repository
4. Create GitHub repo via GitHub CLI (free)
5. Push code to GitHub
6. Enable GitHub Pages OR deploy to Vercel via CLI
7. Verify deployment is live
8. Store deployment URL

**Required Setup:**
- GitHub CLI (`gh`) authenticated
- Vercel CLI (`vercel`) authenticated (optional)
- GitHub Personal Access Token for API access

### 5. Social Media Module

**Platforms:**
- **Twitter/X:** Using free tier API or automation
- **LinkedIn:** Using official API (requires manual app approval)

**Free Posting Options:**

**Option A: Twitter API v2 Free Tier**
- 1,500 tweets per month (50/day limit is sufficient)
- Requires Bearer Token (free)
- Use `tweepy` library

**Option B: LinkedIn API**
- Free but requires app approval process
- Use `linkedin-api` or direct REST API
- OAuth 2.0 authentication

**Option C: Manual automation (fallback)**
- Generate posts and save to `pending_posts.json`
- Use browser automation (Playwright) to post
- Requires browser to be running (less reliable)

**Post Generation:**

```python
def generate_social_post(project_name, description, url, trends):
    prompt = f"""
    Create two engaging social media posts for this project:

    Project: {project_name}
    Description: {description}
    Live URL: {url}
    Trending topics it relates to: {trends}

    Generate:
    1. Twitter post (280 chars max, include emoji, hashtags)
    2. LinkedIn post (1000 chars, professional tone, story-driven)

    Make it:
    - Authentic and humble, not overly promotional
    - Highlight the problem it solves
    - Include a call-to-action
    - Reference current trends naturally
    """

    # Call GPT-4 to generate posts
    return {"twitter": "...", "linkedin": "..."}
```

**Rate Limiting:**
- Twitter: Max 50 posts/day (we post 1/day)
- LinkedIn: Max 100 posts/day (we post 1/day)

### 6. Scheduling & Orchestration

**Free Cron Options:**

**Option A: GitHub Actions (Recommended)**
- Free for public repositories
- 2,000 minutes/month (plenty for daily 5-min job)
- Native git integration
- Secrets management built-in

```yaml
# .github/workflows/daily-goon.yml
name: Daily GoonBot
on:
  schedule:
    - cron: '0 14 * * *'  # 6 AM PT = 2 PM UTC
  workflow_dispatch:  # Manual trigger

jobs:
  goon:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python goonroutine.py
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          TWITTER_BEARER_TOKEN: ${{ secrets.TWITTER_BEARER_TOKEN }}
          LINKEDIN_ACCESS_TOKEN: ${{ secrets.LINKEDIN_ACCESS_TOKEN }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

**Option B: Render Cron Jobs**
- Free tier available
- Can run Python scripts on schedule
- Less integrated than GitHub Actions

**Option C: PythonAnywhere**
- Free tier with scheduled tasks
- 1 scheduled task allowed
- Good for simple Python scripts

**Recommendation:** Use GitHub Actions (most integrated, reliable, free)

### 7. Data & Logging

**Storage (Free Options):**
- **GitHub Repo:** Store daily logs as JSON/Markdown
- **Google Sheets API:** Free, 10M cells, good for metrics
- **Local SQLite:** Stored in repo, version controlled

**Metrics to Track:**
```json
{
  "date": "2026-01-29",
  "trends_discovered": 12,
  "idea_generated": "TweetThread AI",
  "code_lines": 487,
  "deployment_url": "https://tweetthread-ai.vercel.app",
  "github_url": "https://github.com/23jmo/tweetthread-ai",
  "twitter_post_id": "123456789",
  "linkedin_post_id": "987654321",
  "twitter_engagement": {
    "likes": 0,
    "retweets": 0,
    "replies": 0
  },
  "status": "success",
  "errors": []
}
```

**Log Storage:**
- Daily log files: `logs/2026-01-29.json`
- Summary dashboard: `dashboard.md` (auto-generated)
- Commit logs to git daily

## Project Structure

```
goonbot/
├── .github/
│   └── workflows/
│       └── daily-goon.yml          # GitHub Actions scheduler
├── modules/
│   ├── trend_scraper.py            # Scrape HN, Reddit, GitHub
│   ├── idea_generator.py           # GPT-4 idea generation
│   ├── code_generator.py           # GPT-4 code generation
│   ├── deployer.py                 # Deploy to GitHub/Vercel
│   ├── social_poster.py            # Post to Twitter/LinkedIn
│   └── logger.py                   # Metrics and logging
├── projects/                       # Generated projects stored here
│   └── 2026-01-29-tweetthread-ai/
├── logs/                           # Daily execution logs
│   └── 2026-01-29.json
├── config/
│   ├── prompts.py                  # LLM prompt templates
│   └── settings.py                 # Configuration
├── .env.example                    # Example environment variables
├── .gitignore
├── requirements.txt
├── goonroutine.py                  # Main orchestrator
├── PRD.md                          # This document
└── README.md
```

## Environment Variables

```bash
# OpenAI
OPENAI_API_KEY=sk-...

# GitHub
GITHUB_TOKEN=ghp_...              # Personal access token
GITHUB_USERNAME=23jmo

# Twitter API v2 (Free Tier)
TWITTER_BEARER_TOKEN=...
TWITTER_API_KEY=...
TWITTER_API_SECRET=...
TWITTER_ACCESS_TOKEN=...
TWITTER_ACCESS_SECRET=...

# LinkedIn (Optional, requires app approval)
LINKEDIN_ACCESS_TOKEN=...
LINKEDIN_CLIENT_ID=...
LINKEDIN_CLIENT_SECRET=...

# Deployment
VERCEL_TOKEN=...                  # Optional, for Vercel CLI

# Settings
TIMEZONE=America/Los_Angeles
DAILY_RUN_TIME=06:00
```

## API Rate Limits & Costs

### Free Tier Limits:

**OpenAI GPT-4:**
- ⚠️ NOT FREE - ~$0.03/1K tokens (input), $0.06/1K tokens (output)
- Estimated daily cost: $0.50-$1.00 per project
- Monthly cost: ~$15-$30

**Twitter API v2 Free:**
- ✅ 1,500 tweets/month
- ✅ 500K tweet reads/month
- ✅ Sufficient for 1 post/day + trend reading

**Reddit API:**
- ✅ Completely free
- ✅ 100 requests/minute
- ✅ No auth required for read-only

**Hacker News API:**
- ✅ Completely free
- ✅ No rate limits
- ✅ No auth required

**GitHub API:**
- ✅ 5,000 requests/hour (authenticated)
- ✅ Unlimited public repo creation
- ✅ Free GitHub Pages hosting

**GitHub Actions:**
- ✅ 2,000 minutes/month (free tier)
- ✅ ~5 mins/day = 150 mins/month
- ✅ Well within limits

**Vercel:**
- ✅ 100 GB bandwidth/month
- ✅ Unlimited deployments
- ✅ Free custom domains

### Cost Summary:
- **Total Monthly Cost:** $15-$30 (OpenAI only)
- **All other services:** $0 (free tiers)

## Success Metrics

### Technical Metrics:
- **Uptime:** 95%+ successful daily runs
- **Deployment Success:** 90%+ of projects deploy successfully
- **Code Quality:** Projects run without errors on first try

### Social Metrics (30-day targets):
- **Twitter Followers:** +100/month
- **Average Engagement:** 10+ likes per post
- **Viral Posts:** 1+ post with 100+ likes/month
- **LinkedIn Connections:** +50/month

### Portfolio Metrics:
- **Projects Shipped:** 30/month (1/day)
- **GitHub Stars:** 50+ total across all projects
- **Live Deployments:** 25+ active projects

## Risk Mitigation

### API Rate Limits:
- **Solution:** Implement exponential backoff and retry logic
- **Fallback:** Queue failed posts for manual review

### Code Generation Failures:
- **Solution:** 3-retry limit with different prompts
- **Fallback:** Generate simpler project (HTML only)

### Deployment Failures:
- **Solution:** Try GitHub Pages → Vercel → just GitHub repo
- **Fallback:** Post GitHub link even if deployment fails

### Social Media Bans:
- **Solution:** Vary post templates, avoid spammy patterns
- **Fallback:** Manual review queue for suspicious posts

### Cost Overruns:
- **Solution:** Set OpenAI usage alerts at $20/month
- **Fallback:** Reduce token usage with better prompts

## Development Phases

### Phase 1: Core Pipeline (Week 1)
- ✅ Trend scraping (HN, Reddit)
- ✅ Idea generation with GPT-4
- ✅ Basic code generation (HTML apps only)
- ✅ GitHub repo creation
- ✅ Logging system

### Phase 2: Deployment (Week 2)
- ✅ GitHub Pages deployment
- ✅ Vercel deployment (fallback)
- ✅ Deployment verification
- ✅ URL tracking

### Phase 3: Social Media (Week 3)
- ✅ Twitter API integration
- ✅ LinkedIn API integration (if approved)
- ✅ Post generation with GPT-4
- ✅ Engagement tracking

### Phase 4: Automation (Week 4)
- ✅ GitHub Actions setup
- ✅ Secrets management
- ✅ Error handling and retries
- ✅ Daily monitoring dashboard

### Phase 5: Optimization (Ongoing)
- Better prompt engineering
- More diverse project types
- A/B testing social posts
- Analytics and improvements

## Launch Checklist

- [ ] Set up all API keys in GitHub Secrets
- [ ] Test full pipeline manually
- [ ] Verify GitHub Actions runs successfully
- [ ] Create Twitter developer account
- [ ] Apply for LinkedIn API access (optional)
- [ ] Set up monitoring/alerts
- [ ] Document manual override process
- [ ] Create first project manually to test
- [ ] Enable GitHub Actions schedule
- [ ] Monitor first week of automated runs

## Future Enhancements

### Potential Additions:
- **Video demos:** Generate screen recordings with Playwright
- **Blog posts:** Auto-publish to Dev.to or Medium
- **Email newsletter:** Weekly digest of projects
- **Analytics dashboard:** Web UI showing metrics
- **Community features:** Let users suggest project ideas
- **Multi-language:** Generate Python, Rust, Go projects
- **Mobile apps:** Generate React Native projects
- **API monetization:** Offer generated code as API

### Advanced Features:
- **Self-improvement:** Analyze which projects go viral, optimize prompts
- **A/B testing:** Generate 2 versions, post better one
- **Trend prediction:** Use ML to predict what will trend tomorrow
- **Collaboration:** Auto-respond to GitHub issues/PRs on generated projects

## Appendix: Free Tool Alternatives

### If Twitter API becomes paid:
- Use Mastodon API (completely free)
- Use Bluesky API (free)
- Use Threads API (when available)

### If OpenAI becomes too expensive:
- Use Anthropic Claude (similar pricing)
- Use Groq (free tier with Llama models)
- Use Together.ai (free credits)
- Use Hugging Face Inference API (free tier)

### If GitHub Actions limits hit:
- Use GitLab CI (2,000 minutes/month free)
- Use Circle CI (free tier)
- Use a local cron job + git push

---

**Document Version:** 1.0
**Last Updated:** 2026-01-29
**Owner:** @23jmo
**Status:** Ready for Implementation
