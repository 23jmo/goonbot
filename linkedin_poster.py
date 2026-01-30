"""
LinkedIn Posting Module
Handles post generation and posting to LinkedIn using OAuth 2.0
"""

import os
import requests
from dotenv import load_dotenv
import openai

load_dotenv()


class LinkedInPoster:
    def __init__(self):
        """Initialize LinkedIn API client with OAuth 2.0 credentials"""
        self.access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")
        self.person_urn = os.getenv("LINKEDIN_PERSON_URN")

        if not all([self.access_token, self.person_urn]):
            raise ValueError("Missing LinkedIn API credentials in .env file")

        self.api_url = "https://api.linkedin.com/v2/ugcPosts"
        self.headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }

    def generate_linkedin_post(self, app_idea, github_url=None):
        """
        Generate a professional LinkedIn post about the app idea using GPT-4

        Args:
            app_idea: The app idea description
            github_url: Optional GitHub repository URL

        Returns:
            Generated LinkedIn post text
        """
        prompt = f"""Generate a professional LinkedIn post about this app idea:

{app_idea}

Requirements:
- Professional and engaging tone
- 3-5 paragraphs
- Include a hook in the first sentence
- Explain the problem it solves
- Highlight key features and benefits
- Include a call-to-action
- Use 3-5 relevant hashtags at the end
- Add strategic line breaks for readability
{"- Mention the GitHub repository: " + github_url if github_url else ""}
- Aim for 1300 characters or less (LinkedIn's limit is 3000)

Generate only the post text, nothing else."""

        response = openai.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )

        post = response.choices[0].message.content.strip()

        # Ensure post is within LinkedIn's character limit
        if len(post) > 3000:
            post = post[:2997] + "..."

        return post

    def post_to_linkedin(self, post_text):
        """
        Post content to LinkedIn

        Args:
            post_text: The text to post

        Returns:
            Post response object with ID and details
        """
        post_data = {
            "author": self.person_urn,
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": post_text
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }

        try:
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=post_data
            )

            if response.status_code in [200, 201]:
                post_id = response.json().get("id", "")
                return {
                    "success": True,
                    "post_id": post_id,
                    "response": response.json(),
                    "post_text": post_text
                }
            else:
                return {
                    "success": False,
                    "status_code": response.status_code,
                    "error": response.text,
                    "post_text": post_text
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "post_text": post_text
            }

    def post_with_link(self, post_text, link_url, link_title=None, link_description=None):
        """
        Post content to LinkedIn with a link preview

        Args:
            post_text: The text to post
            link_url: URL to share
            link_title: Optional title for the link
            link_description: Optional description for the link

        Returns:
            Post response object with ID and details
        """
        post_data = {
            "author": self.person_urn,
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": post_text
                    },
                    "shareMediaCategory": "ARTICLE",
                    "media": [
                        {
                            "status": "READY",
                            "originalUrl": link_url,
                            "title": {
                                "text": link_title or link_url
                            },
                            "description": {
                                "text": link_description or ""
                            }
                        }
                    ]
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }

        try:
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=post_data
            )

            if response.status_code in [200, 201]:
                post_id = response.json().get("id", "")
                return {
                    "success": True,
                    "post_id": post_id,
                    "response": response.json(),
                    "post_text": post_text
                }
            else:
                return {
                    "success": False,
                    "status_code": response.status_code,
                    "error": response.text,
                    "post_text": post_text
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "post_text": post_text
            }

    def post_app_announcement(self, app_idea, github_url=None):
        """
        Complete workflow: Generate and post a LinkedIn announcement about an app

        Args:
            app_idea: The app idea description
            github_url: Optional GitHub repository URL

        Returns:
            Result dictionary with post details
        """
        post = self.generate_linkedin_post(app_idea, github_url)

        if github_url:
            # Extract repo name for title
            repo_name = github_url.split("/")[-1]
            result = self.post_with_link(
                post,
                github_url,
                link_title=f"Check out {repo_name} on GitHub",
                link_description="View the source code and contribute!"
            )
        else:
            result = self.post_to_linkedin(post)

        return result


def test_linkedin_poster():
    """Test function to verify LinkedIn posting works"""
    poster = LinkedInPoster()

    test_idea = """A productivity app that uses AI to automatically organize your daily tasks
    based on priority, energy levels, and deadlines. It learns your work patterns and suggests
    optimal times for different types of work."""

    print("Generating LinkedIn post...")
    post = poster.generate_linkedin_post(test_idea)
    print(f"\nGenerated post:\n{post}\n")
    print(f"Character count: {len(post)}")

    # Uncomment to actually post:
    # result = poster.post_to_linkedin(post)
    # print(f"\nPosting result: {result}")


if __name__ == "__main__":
    test_linkedin_poster()
