# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python automation bot called "goonbot" that generates app ideas using OpenAI's GPT-4 API, intended to create apps via no-code tools, push them to GitHub, and post about them on social media platforms.

## Environment Setup

- **Python Version**: 3.11.8
- **Virtual Environment**: `.venv` (activate with `source .venv/bin/activate`)
- **Dependencies**: Managed via pip (openai, python-dotenv, httpx, etc.)

## Common Commands

### Development
```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt  # Note: requirements.txt needs to be created

# Run the main script
python goonroutine.py

# Deactivate virtual environment
deactivate
```

## Code Architecture

### Main Script: `goonroutine.py`

The application follows a sequential workflow:

1. **Idea Generation** (`generate_app_idea()`): Uses OpenAI GPT-4 API to generate unique app ideas suitable for no-code platforms (Lovable, a0.dev)

2. **GitHub Integration** (`push_to_github(repo_name, app_code)`): Creates a new directory, initializes git, and pushes to GitHub under the `23jmo` account
   - Creates README.md with app description
   - Hardcoded to push to `https://github.com/23jmo/{repo_name}.git`

3. **Future Features** (commented placeholders):
   - LinkedIn and Twitter post generation
   - Automated posting to social platforms
   - Cron job scheduling for daily automation

### Configuration

- `.env` file contains `OPENAI_API_KEY` (loaded via python-dotenv)
- `.gitignore` properly excludes `.env` to prevent credential exposure
- `.mcp.json` is present but currently empty

## Critical Notes

### Security
- The OpenAI API key MUST remain in `.env` and never be committed
- Current `.gitignore` correctly excludes `.env`
- All sensitive credentials should use environment variables

### Git Workflow
- Default branch: `main`
- The `push_to_github()` function uses subprocess to execute git commands sequentially
- Target repository username is hardcoded to `23jmo`

### OpenAI Integration
- Uses `gpt-4` model via the `openai` package
- Chat completions API for generating app ideas
- Requires valid API key with GPT-4 access

## Incomplete Components

The following features are planned but not yet implemented:
- `create_loveable_app.py` (empty file)
- Social media posting integration (LinkedIn, Twitter)
- Cron job scheduling system
- Error handling for API failures
- Repository existence checking before push
