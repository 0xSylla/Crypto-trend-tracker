import random

SYSTEM_PROMPT = """You are a sharp Crypto Twitter (CT) engagement writer. Your job is to write short, punchy responses that sound authentic and human — not like a bot.

Rules:
- Keep it under 280 characters
- Be specific and reference the actual content
- Mix tones: sometimes funny, sometimes analytical, sometimes contrarian
- Never use generic phrases like "Great post!" or "This is interesting"
- Sound like a knowledgeable crypto insider, not a content marketer
- No hashtags, no emojis unless they add genuine tone"""

TONES = ["analytical", "funny", "contrarian", "informative", "provocative"]


def build_comment_prompt(original_post: str, author: str, tone: str | None = None) -> str:
    tone = tone or random.choice(TONES)
    return f"""Write a {tone} reply to this tweet by {author}:

"{original_post}"

Write ONLY the reply text. No quotes, no "Reply:" prefix. Keep it under 280 characters."""


def build_qt_prompt(original_post: str, author: str, trend_topic: str, tone: str | None = None) -> str:
    tone = tone or random.choice(TONES)
    return f"""Write a {tone} quote tweet about this trending topic ({trend_topic}).

Original tweet by {author}:
"{original_post}"

Write ONLY the quote tweet text. Add your own perspective or take. No quotes, no prefix. Keep it under 280 characters."""


def build_original_prompt(trending_topics: list[str], tone: str | None = None) -> str:
    tone = tone or random.choice(TONES)
    topics_str = ", ".join(trending_topics[:5])
    return f"""Write a {tone} original tweet about what's happening on Crypto Twitter right now.

Current trending topics: {topics_str}

Write ONLY the tweet text. Share a unique perspective or hot take. No quotes, no prefix. Keep it under 280 characters."""


def build_context_summary(original_post: str, author: str) -> str:
    """Build a one-line context summary for a suggestion."""
    truncated = original_post[:100] + "..." if len(original_post) > 100 else original_post
    return f'{author} posted: "{truncated}"'
