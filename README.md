# Goonroutine - Automated App Creation & Social Media Pipeline

An automated system that generates app ideas using GPT-4, creates GitHub repositories, and posts announcements to Twitter and LinkedIn.

## Features

- **AI-Powered App Idea Generation** - Uses GPT-4 to create unique, innovative app concepts
- **Twitter Integration** - Automatically generates and posts engaging tweets (280 char limit)
- **LinkedIn Integration** - Creates professional posts with rich formatting
- **GitHub Automation** - Pushes generated apps to GitHub repositories
- **Scheduled Posting** - Daily automation support via cron jobs

## Project Structure

```
.
├── goonroutine.py          # Main orchestration script
├── twitter_poster.py       # Twitter API integration module
├── linkedin_poster.py      # LinkedIn API integration module
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # This file
```

## Setup

### 1. Install Dependencies

```bash
# Activate virtual environment
source .venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 2. Configure API Credentials

Copy the example environment file and add your credentials:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

#### OpenAI API
- Get your API key from: https://platform.openai.com/api-keys

#### Twitter API (Required for Twitter posting)
- Create an app at: https://developer.twitter.com/en/portal/dashboard
- Enable OAuth 1.0a authentication
- Generate API keys and access tokens
- Required scopes: `tweet.read`, `tweet.write`, `users.read`

#### LinkedIn API (Required for LinkedIn posting)
- Create an app at: https://www.linkedin.com/developers/apps
- Request access to the Share API
- Generate OAuth 2.0 access token
- Get your Person URN from: https://api.linkedin.com/v2/me

#### GitHub
- Add your GitHub username for repository operations

### 3. Test the Modules

Test Twitter posting:
```bash
python twitter_poster.py
```

Test LinkedIn posting:
```bash
python linkedin_poster.py
```

## Usage

### Basic Usage

Run the complete pipeline without creating a GitHub repo:
```bash
python goonroutine.py
```

### With GitHub Repository Creation

Edit `goonroutine.py` and set `create_repo=True` in the main function:
```python
def main():
    run_daily_routine(create_repo=True)
```

Then run:
```bash
python goonroutine.py
```

### Manual Control

```python
from goonroutine import generate_app_idea, post_to_social_media

# Generate an idea
idea = generate_app_idea()

# Post to social media
results = post_to_social_media(idea, github_url="https://github.com/user/repo")
```

## Module Documentation

### twitter_poster.py

```python
from twitter_poster import TwitterPoster

poster = TwitterPoster()

# Generate a tweet
tweet = poster.generate_tweet(app_idea, github_url="https://github.com/...")

# Post the tweet
result = poster.post_tweet(tweet)

# Complete workflow
result = poster.post_app_announcement(app_idea, github_url)
```

### linkedin_poster.py

```python
from linkedin_poster import LinkedInPoster

poster = LinkedInPoster()

# Generate a LinkedIn post
post = poster.generate_linkedin_post(app_idea, github_url="https://github.com/...")

# Post to LinkedIn
result = poster.post_to_linkedin(post)

# Post with link preview
result = poster.post_with_link(post, link_url, link_title, link_description)

# Complete workflow
result = poster.post_app_announcement(app_idea, github_url)
```

## Automation with Cron

To run daily at 9 AM:

```bash
# Edit crontab
crontab -e

# Add this line (adjust path to your project)
0 9 * * * cd /path/to/project && .venv/bin/python goonroutine.py >> logs/daily_run.log 2>&1
```

## Character Limits

- **Twitter**: 280 characters max
- **LinkedIn**: 3,000 characters max (recommended: 1,300 for better engagement)

## Error Handling

All modules include comprehensive error handling:
- API credential validation on initialization
- Graceful error messages with detailed logging
- Success/failure status in return values
- Character limit enforcement

## Security Notes

- Never commit `.env` file (already in `.gitignore`)
- Rotate API tokens regularly
- Use environment variables for all sensitive data
- Review generated content before posting to production accounts

## API Rate Limits

Be aware of rate limits:
- **Twitter**: 50 tweets per 24 hours (user context)
- **LinkedIn**: 100 posts per day per member
- **OpenAI**: Depends on your plan (typically 3-200 requests/min)

## Troubleshooting

### Twitter Authentication Error
- Verify all 5 Twitter credentials are set in `.env`
- Ensure your Twitter app has read/write permissions
- Check that OAuth 1.0a is enabled

### LinkedIn Authentication Error
- Ensure your LinkedIn app has Share API access
- Verify your access token hasn't expired (tokens expire after 60 days)
- Check your Person URN format: `urn:li:person:XXXXXXXXX`

### OpenAI API Error
- Verify API key is valid and has credits
- Check you have access to GPT-4 model
- Monitor rate limits

## Future Enhancements

- [ ] Support for Instagram Stories
- [ ] Image generation for posts using DALL-E
- [ ] Analytics tracking for post performance
- [ ] A/B testing for different post formats
- [ ] Integration with no-code platforms (Lovable, a0.dev)
- [ ] Webhook support for real-time notifications

## License

MIT License

## Contributing

This is a personal automation project. Feel free to fork and adapt for your needs.
