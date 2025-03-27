# first we need to get gpt to generate an idea

import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_app_idea():
    prompt = "Generate a unique app idea that can be built using a no-code tool like Lovable or a0.dev."
    response = openai.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# then that idea gets created by loveable 



# we push that to a git repository 

import os
import subprocess

def push_to_github(repo_name, app_code):
    os.makedirs(repo_name, exist_ok=True)
    with open(f"{repo_name}/README.md", "w") as f:
        f.write(f"# {repo_name}\n\n{app_code}")

    commands = [
        f"cd {repo_name}",
        "git init",
        "git add .",
        'git commit -m "Initial commit"',
        "git branch -M main",
        f"git remote add origin https://github.com/YOUR_USERNAME/{repo_name}.git",
        "git push -u origin main"
    ]

    for cmd in commands:
        subprocess.run(cmd, shell=True)
# then we generate a linkedin post and twitter post
# we post 
# we do this every day with a cron job 

def main():
  idea = generate_app_idea()
  print(idea)  
  
  
main()