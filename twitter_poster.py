"""
Twitter Posting Module
Handles tweet generation and posting to Twitter using OAuth 1.0a
"""

import os
import tweepy
from dotenv import load_dotenv
import openai

load_dotenv()


class TwitterPoster:
    def __init__(self):
        """Initialize Twitter API client with OAuth 1.0a credentials"""
        self.api_key = os.getenv("TWITTER_API_KEY")
        self.api_secret = os.getenv("TWITTER_API_SECRET")
        self.access_token = os.getenv("TWITTER_ACCESS_TOKEN")
        self.access_token_secret = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")
        self.bearer_token = os.getenv("TWITTER_BEARER_TOKEN")

        if not all([self.api_key, self.api_secret, self.access_token,
                   self.access_token_secret, self.bearer_token]):
            raise ValueError("Missing Twitter API credentials in .env file")

        # Initialize Tweepy client for Twitter API v2
        self.client = tweepy.Client(
            bearer_token=self.bearer_token,
            consumer_key=self.api_key,
            consumer_secret=self.api_secret,
            access_token=self.access_token,
            access_token_secret=self.access_token_secret
        )

    def generate_tweet(self, app_idea, github_url=None):
        """
        Generate an engaging tweet about the app idea using GPT-4

        Args:
            app_idea: The app idea description
            github_url: Optional GitHub repository URL

        Returns:
            Generated tweet text (max 280 characters)
        """
        prompt = f"""Generate an engaging, concise tweet (max 280 characters) about this app idea:

{app_idea}

Requirements:
- Make it exciting and engaging
- Include 2-3 relevant hashtags
- Use emojis strategically (1-2 max)
- Focus on the value proposition
- Make it shareable
{"- Include the GitHub URL: " + github_url if github_url else ""}
- Stay under 280 characters

Generate only the tweet text, nothing else."""

        response = openai.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.8,
            max_tokens=100
        )

        tweet = response.choices[0].message.content.strip()

        # Ensure tweet is within Twitter's character limit
        if len(tweet) > 280:
            tweet = tweet[:277] + "..."

        return tweet

    def post_tweet(self, tweet_text):
        """
        Post a tweet to Twitter

        Args:
            tweet_text: The text to tweet

        Returns:
            Tweet response object with ID and URL
        """
        try:
            response = self.client.create_tweet(text=tweet_text)
            tweet_id = response.data['id']
            tweet_url = f"https://twitter.com/user/status/{tweet_id}"

            return {
                "success": True,
                "tweet_id": tweet_id,
                "tweet_url": tweet_url,
                "tweet_text": tweet_text
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "tweet_text": tweet_text
            }

    def post_app_announcement(self, app_idea, github_url=None):
        """
        Complete workflow: Generate and post a tweet about an app

        Args:
            app_idea: The app idea description
            github_url: Optional GitHub repository URL

        Returns:
            Result dictionary with tweet details
        """
        tweet = self.generate_tweet(app_idea, github_url)
        result = self.post_tweet(tweet)

        return result


def test_twitter_poster():
    """Test function to verify Twitter posting works"""
    poster = TwitterPoster()

    test_idea = """A productivity app that uses AI to automatically organize your daily tasks
    based on priority, energy levels, and deadlines. It learns your work patterns and suggests
    optimal times for different types of work."""

    print("Generating tweet...")
    tweet = poster.generate_tweet(test_idea)
    print(f"\nGenerated tweet:\n{tweet}\n")
    print(f"Character count: {len(tweet)}")

    # Uncomment to actually post:
    # result = poster.post_tweet(tweet)
    # print(f"\nPosting result: {result}")


if __name__ == "__main__":
    test_twitter_poster()
