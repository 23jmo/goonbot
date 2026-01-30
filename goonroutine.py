"""
Goonroutine - Automated App Creation and Social Media Pipeline
Daily automation for generating app ideas, creating apps, and posting to social media
"""

import openai
import os
import subprocess
from dotenv import load_dotenv
from datetime import datetime
from twitter_poster import TwitterPoster
from linkedin_poster import LinkedInPoster

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")


def generate_app_idea():
    """Generate a unique app idea using GPT-4"""
    prompt = """Generate a unique, innovative app idea that can be built using a no-code tool like Lovable or a0.dev.

Requirements:
- Solve a real problem
- Be achievable with no-code tools
- Have clear value proposition
- Target a specific audience
- Include 2-3 key features

Format your response as:
App Name: [name]
Target Audience: [audience]
Problem: [problem it solves]
Solution: [how it works]
Key Features:
- [feature 1]
- [feature 2]
- [feature 3]
"""

    response = openai.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.9
    )
    return response.choices[0].message.content


def push_to_github(repo_name, app_description, github_username=None):
    """
    Push app to GitHub repository

    Args:
        repo_name: Name of the repository
        app_description: Description/README content
        github_username: GitHub username (from env if not provided)
    """
    if not github_username:
        github_username = os.getenv("GITHUB_USERNAME", "YOUR_USERNAME")

    os.makedirs(repo_name, exist_ok=True)

    # Create README with app description
    with open(f"{repo_name}/README.md", "w") as f:
        f.write(f"# {repo_name}\n\n{app_description}\n\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    # Git operations
    try:
        commands = [
            f"cd {repo_name} && git init",
            f"cd {repo_name} && git add .",
            f'cd {repo_name} && git commit -m "Initial commit - {datetime.now().strftime("%Y-%m-%d")}"',
            f"cd {repo_name} && git branch -M main",
            f"cd {repo_name} && git remote add origin https://github.com/{github_username}/{repo_name}.git",
            f"cd {repo_name} && git push -u origin main"
        ]

        for cmd in commands:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode != 0 and "already exists" not in result.stderr:
                print(f"Warning: {result.stderr}")

        github_url = f"https://github.com/{github_username}/{repo_name}"
        print(f"✓ Pushed to GitHub: {github_url}")
        return github_url

    except Exception as e:
        print(f"Error pushing to GitHub: {e}")
        return None


def post_to_social_media(app_idea, github_url=None):
    """
    Post app announcement to Twitter and LinkedIn

    Args:
        app_idea: The app idea description
        github_url: Optional GitHub repository URL

    Returns:
        Dictionary with results from both platforms
    """
    results = {
        "twitter": None,
        "linkedin": None
    }

    # Post to Twitter
    try:
        twitter = TwitterPoster()
        twitter_result = twitter.post_app_announcement(app_idea, github_url)
        results["twitter"] = twitter_result

        if twitter_result["success"]:
            print(f"✓ Posted to Twitter: {twitter_result.get('tweet_url', 'Success')}")
        else:
            print(f"✗ Twitter posting failed: {twitter_result.get('error', 'Unknown error')}")
    except Exception as e:
        print(f"✗ Twitter error: {e}")
        results["twitter"] = {"success": False, "error": str(e)}

    # Post to LinkedIn
    try:
        linkedin = LinkedInPoster()
        linkedin_result = linkedin.post_app_announcement(app_idea, github_url)
        results["linkedin"] = linkedin_result

        if linkedin_result["success"]:
            print(f"✓ Posted to LinkedIn: Post ID {linkedin_result.get('post_id', 'Success')}")
        else:
            print(f"✗ LinkedIn posting failed: {linkedin_result.get('error', 'Unknown error')}")
    except Exception as e:
        print(f"✗ LinkedIn error: {e}")
        results["linkedin"] = {"success": False, "error": str(e)}

    return results


def run_daily_routine(create_repo=False):
    """
    Complete daily automation routine

    Args:
        create_repo: Whether to actually create and push to GitHub

    Returns:
        Dictionary with all results
    """
    print("=" * 60)
    print("Starting Goonroutine - Daily App Creation Pipeline")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    # Step 1: Generate app idea
    print("\n[1/3] Generating app idea...")
    app_idea = generate_app_idea()
    print(f"\nGenerated Idea:\n{app_idea}\n")

    # Step 2: Push to GitHub (optional)
    github_url = None
    if create_repo:
        print("[2/3] Pushing to GitHub...")
        repo_name = input("Enter repository name: ").strip()
        if repo_name:
            github_url = push_to_github(repo_name, app_idea)
    else:
        print("[2/3] Skipping GitHub push (create_repo=False)")

    # Step 3: Post to social media
    print("\n[3/3] Posting to social media...")
    social_results = post_to_social_media(app_idea, github_url)

    print("\n" + "=" * 60)
    print("Goonroutine Complete!")
    print("=" * 60)

    return {
        "app_idea": app_idea,
        "github_url": github_url,
        "social_media": social_results,
        "timestamp": datetime.now().isoformat()
    }


def main():
    """Main entry point"""
    # Run without creating repo by default (safer for testing)
    # Set create_repo=True to actually push to GitHub
    run_daily_routine(create_repo=False)


if __name__ == "__main__":
    main()
