import requests
import json
import random
from datetime import datetime
import schedule
import time
import os
import base64
from io import BytesIO


# ============ CONFIG ============
ACCESS_TOKEN = os.environ.get("LINKEDIN_ACCESS_TOKEN", "AQWp9aSb4KzR3xjFBGGXIWte2mPZsHDLOxlhTHbb8aKClp-BcZCoZemIAyjOCo4OzHXgKGIOcB54dDTZbcnwiPdBws4RISETN0bpLGo5_TmLAeDgnux__d77kp38bChfQk2zkTCrslsqUnF8DhNidVRRFVE3ntLQaRjUpDSfEy_ounQyH_KMBQU8XliuwxuXBHgGFPitBRi4KRbjFBdBqtPHRQ6yZ21I_nivxA0nP909qceTBC1R95Pbtt_7hDIQbFn9tZbctyKnKrvaI_uuyRFWSieonX7tgd-Y0kUub9Gs33Tw6PhLX5TXrrJ6VrMLgQE3M34nsbbpU74VGril8hjcSF4ZTA")
LINKEDIN_USER_ID = os.environ.get("LINKEDIN_USER_ID", "4gDYiXOxGh")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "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")


# ============ POST TIMES (IST = UTC+5:30) ============
MORNING_POST_TIME = "03:00"  # 8:30 AM IST = 3:00 AM UTC
EVENING_POST_TIME = "13:00"  # 6:30 PM IST = 13:00 UTC


# ============ 100 VIRAL TOPIC BANK ============
TOPICS = [
    # Contrarian Hot Takes
    ("contrarian", "Everyone says post on LinkedIn daily. That is the worst advice I ever followed."),
    ("contrarian", "Thought leadership is dead. Here is what actually builds your brand in 2026."),
    ("contrarian", "Your LinkedIn profile is not a resume. Treating it like one is costing you everything."),
    ("contrarian", "Stop chasing viral posts. Here is what actually drives revenue from LinkedIn."),
    ("contrarian", "The 10x engineer myth is destroying your hiring process."),
    ("contrarian", "Remote work is not dying. Bad managers just want you back in the office."),
    ("contrarian", "No-code will never replace developers. Here is why everyone is wrong."),
    ("contrarian", "Web3 was the biggest tech lie of the decade. Nobody wants to admit it."),
    ("contrarian", "Most AI startups are burning cash with zero path to profitability."),
    ("contrarian", "Junior developers are not becoming obsolete. They are becoming more important."),


    # Fear + Reframe (AI/Future of Work)
    ("fear_reframe", "AI will not take your job. But it will erase one specific type of professional forever."),
    ("fear_reframe", "In 18 months, half of all junior tech roles will look nothing like they do today."),
    ("fear_reframe", "The dangerous thing about AI is not job loss. It is something far more subtle."),
    ("fear_reframe", "ChatGPT is not the future of AI. Here is what actually is."),
    ("fear_reframe", "Every business that ignores AI in 2026 will not exist in 2030."),
    ("fear_reframe", "India is about to produce the next trillion dollar tech company. Here is why."),
    ("fear_reframe", "The dark side of Big Tech that nobody in the industry wants to talk about."),
    ("fear_reframe", "Open source AI is about to make every closed AI model irrelevant."),
    ("fear_reframe", "Your tech stack will be obsolete in 3 years. Here is what to learn instead."),
    ("fear_reframe", "The real reason 90 percent of software projects fail has nothing to do with code."),


    # Experiment Recaps
    ("experiment", "I posted on LinkedIn every day for 30 days. The results destroyed every assumption I had."),
    ("experiment", "I used AI to run my entire content strategy for 60 days. Here is what happened."),
    ("experiment", "I tested 10 different LinkedIn hooks. Only 3 of them actually stopped the scroll."),
    ("experiment", "I rewrote my 5 worst performing posts. The difference was immediate and insane."),
    ("experiment", "I deleted half my LinkedIn posts last month. Here is why and what happened next."),
    ("experiment", "I asked GPT-4o to write my LinkedIn posts for a week. The results were deeply weird."),
    ("experiment", "I turned customer support tickets into LinkedIn content for 30 days straight."),
    ("experiment", "I cold messaged 100 CTOs on LinkedIn. Here is exactly what happened."),
    ("experiment", "I stopped using hashtags for 2 weeks. Here is what my reach did."),
    ("experiment", "I batched an entire month of content in one sitting. Here is my exact workflow."),


    # Data-Backed Frameworks
    ("framework", "The 7 step system I use to turn LinkedIn into a predictable inbound pipeline."),
    ("framework", "The only 3 LinkedIn metrics that actually matter in 2026. Everything else is vanity."),
    ("framework", "My exact workflow to write a high performing LinkedIn post in under 15 minutes."),
    ("framework", "The 5 most profitable types of posts I have ever published. With real numbers."),
    ("framework", "How I turn one 30 minute client call into 30 days of LinkedIn content."),
    ("framework", "The simple content calendar that finally made me consistent after 2 years of failing."),
    ("framework", "My 5 minute LinkedIn profile audit checklist. Most profiles fail step 2."),
    ("framework", "The 80/20 of LinkedIn: 20 percent of my posts drove 80 percent of my results."),
    ("framework", "How to write posts people actually save instead of just liking and scrolling past."),
    ("framework", "The exact structure I use for every high comment post I publish."),


    # Personal Story + Lesson
    ("story", "The pricing mistake that cost my business 50k last year. I will never make it again."),
    ("story", "Three years ago I almost quit the tech industry entirely. That decision changed everything."),
    ("story", "The biggest leadership mistake I made in my first CTO role."),
    ("story", "I thought I had found my dream role. Two weeks later I was updating my resume."),
    ("story", "The client who fired us turned out to be the best thing that ever happened to us."),
    ("story", "We closed our biggest deal ever from a single LinkedIn post. Full breakdown inside."),
    ("story", "The day I stopped being an engineer and started thinking like a founder."),
    ("story", "My worst month in tech taught me the most important lesson of my career."),
    ("story", "I built a personal brand completely by accident. Here is what I would do differently."),
    ("story", "The moment I realised LinkedIn was not a job board but a business engine."),


    # Spicy Opinions
    ("opinion", "Most CTOs are actually terrible at technology. The job is 80 percent politics."),
    ("opinion", "Hustle culture in tech is not ambition. It is a trauma response dressed up as productivity."),
    ("opinion", "The reason your startup is failing is not your product. It is your ego."),
    ("opinion", "India produces the best engineers in the world and pays them the worst. That ends now."),
    ("opinion", "VC funding is not validation. It is a timer counting down to your failure."),
    ("opinion", "Most technical debt is not a tech problem. It is a management problem."),
    ("opinion", "The best developers I know never went to a top tier college. Credentials are a scam."),
    ("opinion", "Agile has become the thing it was created to replace. A bureaucratic waste of time."),
    ("opinion", "Your company does not have a talent problem. It has a leadership problem."),
    ("opinion", "The 4 day work week will become standard in tech within 5 years. Fight me on this."),


    # AI Tools & Productivity
    ("tools", "25 AI tools I actually use to run my business in 2026. Grouped by use case."),
    ("tools", "These 5 AI tools replaced 20 hours of manual work every single week for me."),
    ("tools", "My exact AI stack for building, marketing, and selling software in 2026."),
    ("tools", "The AI tools that are genuinely useful versus the ones that are just hype."),
    ("tools", "How I use AI to generate an entire month of content in under 2 hours."),
    ("tools", "Stop paying for software you can now replace with a single AI prompt."),
    ("tools", "The AI workflow that turned me from a solo developer into a one person studio."),
    ("tools", "7 AI tools every developer should be using right now but probably is not."),
    ("tools", "How I automated 80 percent of my business using tools that did not exist 2 years ago."),
    ("tools", "The honest truth about which AI coding tools actually make you faster."),


    # Industry Insights
    ("insight", "Why Python is eating every other programming language alive in 2026."),
    ("insight", "The real cost of technical debt in startups nobody talks about honestly."),
    ("insight", "Why the best software products are built by the smallest teams."),
    ("insight", "The one interview question that tells me everything I need to know about a candidate."),
    ("insight", "What 10 years in tech actually teaches you that nobody puts in a course."),
    ("insight", "The difference between engineers who get promoted and those who stay stuck."),
    ("insight", "Why most product roadmaps are works of fiction and what to do instead."),
    ("insight", "The silent killer of every high performing engineering team."),
    ("insight", "Why the best tech founders I know are obsessively good at one thing."),
    ("insight", "What I learned about building products by studying 50 failed startups."),


    # Community & Engagement
    ("engagement", "Tell me your most controversial opinion about AI. I will share mine in the comments."),
    ("engagement", "Drop your biggest challenge in tech right now. I read every single comment."),
    ("engagement", "What is the one thing nobody told you before you joined the tech industry?"),
    ("engagement", "The best career advice I ever received in tech came from someone with no degree."),
    ("engagement", "What tool or habit has made the biggest difference to your productivity this year?"),
    ("engagement", "If you could give one piece of advice to a developer just starting out, what is it?"),
    ("engagement", "What is the most overrated skill in tech right now? I have a strong opinion on this."),
    ("engagement", "The question I ask every founder before I decide to work with them."),
    ("engagement", "What does your perfect tech stack look like in 2026? Let us debate this."),
    ("engagement", "If you lost your job tomorrow because of AI, what would you do next?"),


    # Motivational but Specific
    ("motivational", "You are one post away from your next opportunity. Stop waiting to be perfect."),
    ("motivational", "The gap between where you are and where you want to be is just consistent output."),
    ("motivational", "Every senior engineer I respect was once terrified to share their opinion publicly."),
    ("motivational", "Stop waiting for permission to call yourself an expert. You already know enough."),
    ("motivational", "The developers who will win the next decade are the ones building in public right now."),
    ("motivational", "Consistency beats talent on LinkedIn every single time. I have the data to prove it."),
    ("motivational", "Your career in tech is not a ladder. It is a jungle gym. Start climbing sideways."),
    ("motivational", "The most dangerous thing you can do in 2026 is keep your knowledge to yourself."),
    ("motivational", "Nobody remembers the developer who stayed quiet. Start sharing what you know."),
    ("motivational", "If you are scared to post on LinkedIn, that fear is exactly why you need to do it."),
]


USED_TOPICS = []


# ============ CAPTION FRAMEWORKS ============
FRAMEWORKS = {
    "contrarian": """Write a viral LinkedIn post using the CONTRARIAN framework.
Topic: {topic}
Structure:
- Line 1: State the popular belief boldly then immediately challenge it
- Lines 2-4: Short punchy sentences explaining why the mainstream is wrong
- Middle: 2-3 specific stats or real examples backing your position
- End: One sharp controversial question that forces people to pick a side
Tone: Bold, opinionated, zero corporate speak, raw and real
Length: 150-200 words max
End with exactly 4 hashtags: 1 broad (#AI or #Tech), 2 mid-tier, 1 niche""",


    "fear_reframe": """Write a viral LinkedIn post using the FEAR + REFRAME framework.
Topic: {topic}
Structure:
- Line 1: Start with a shocking statement about what is changing or disappearing
- Lines 2-4: Build the fear with real data points and industry examples
- Middle: Reframe — explain the nuanced reality behind the fear
- End: Empower the reader with one specific action they can take today
Tone: Urgent but not doom and gloom, data-driven, bold
Length: 150-200 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",


    "experiment": """Write a viral LinkedIn post using the EXPERIMENT RECAP framework.
Topic: {topic}
Structure:
- Line 1: State what you tested and for how long — make it sound insane or surprising
- Lines 2-3: Set up what you expected vs what actually happened
- Middle: 3-4 specific surprising results with numbers where possible
- End: One key lesson and a question asking what others have experienced
Tone: Honest, data-driven, conversational, no fluff
Length: 150-200 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",


    "framework": """Write a viral LinkedIn post using the STEP BY STEP FRAMEWORK format.
Topic: {topic}
Structure:
- Line 1: Bold promise of the outcome this framework delivers
- Line 2: One line credibility or context (how long you have used it, what it produced)
- Middle: 5-7 numbered steps, each one short and punchy (one line each)
- End: Tell people to save this post and ask which step they struggle with most
Tone: Tactical, specific, zero filler, every line earns its place
Length: 150-200 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",


    "story": """Write a viral LinkedIn post using the PERSONAL STORY + LESSON framework.
Topic: {topic}
Structure:
- Line 1: Start mid-story with a vulnerable or surprising confession
- Lines 2-5: Short punchy story beats building tension (what happened, stakes, conflict)
- Lesson: One clear principle others can apply immediately
- End: Ask readers to share a similar experience to drive comments
Tone: Vulnerable, real, human — zero corporate polish
Length: 150-200 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",


    "opinion": """Write a viral LinkedIn post using the SPICY OPINION framework.
Topic: {topic}
Structure:
- Line 1: State the opinion as boldly and directly as possible — no softening
- Lines 2-4: Back it up with 2-3 observations, data points, or examples
- Middle: Acknowledge the counterargument briefly then dismantle it
- End: Double down on your position and ask if people agree or disagree
Tone: Fearless, direct, zero hedging, this is a hill worth dying on
Length: 150-200 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",


    "tools": """Write a viral LinkedIn post using the TOOLS + UTILITY framework.
Topic: {topic}
Structure:
- Line 1: Bold promise (save time, make money, do more with less)
- Line 2: Credibility line (how long tested, what result produced)
- Middle: List 5-7 specific tools or tactics, one line each with the exact benefit
- End: Tell people to save this and ask what tool they cannot live without
Tone: Practical, specific, no generic descriptions — every tool gets a real use case
Length: 150-200 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",


    "insight": """Write a viral LinkedIn post using the INDUSTRY INSIGHT framework.
Topic: {topic}
Structure:
- Line 1: A counter-intuitive industry truth stated as fact
- Lines 2-4: Explain why most people get this wrong
- Middle: 2-3 specific examples or data points proving your insight
- End: The one thing readers should change about how they think about this
Tone: Expert, confident, backed by experience not just opinion
Length: 150-200 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",


    "engagement": """Write a viral LinkedIn post using the COMMUNITY ENGAGEMENT framework.
Topic: {topic}
Structure:
- Line 1: Ask a bold or provocative question that everyone in tech has an opinion on
- Lines 2-4: Share your own answer briefly and honestly
- Middle: Explain why this question matters right now in 2026
- End: Explicitly invite disagreement and tell people to drop their take in comments
Tone: Conversational, curious, genuinely interested in other views
Length: 100-150 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",


    "motivational": """Write a viral LinkedIn post using the SPECIFIC MOTIVATION framework.
Topic: {topic}
Structure:
- Line 1: One sharp truth that stops a tech professional mid-scroll
- Lines 2-4: Back it up with a specific observation or mini story
- Middle: The one mindset shift or action that changes everything
- End: A direct challenge to the reader to do one specific thing today
Tone: Direct, warm but firm, no empty inspiration — every line must be earned
Length: 120-160 words max
End with exactly 4 hashtags: 1 broad, 2 mid-tier, 1 niche""",
}


# ============ GENERATE CAPTION ============
def generate_caption(topic_type, topic):
    print(f"📝 Generating {topic_type} caption...")
    framework = FRAMEWORKS[topic_type].format(topic=topic)


    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }
    body = {
        "model": "gpt-4o",
        "messages": [
            {
                "role": "system",
                "content": """You are Hardik Mudgal — a bold, opinionated Tech/AI/Software professional 
                posting on LinkedIn. You have strong opinions, back them with data, write in short punchy 
                sentences, and never use corporate speak. Your posts stop people mid-scroll and drive 
                massive comment sections. You write like a human, not like an AI."""
            },
            {
                "role": "user",
                "content": framework
            }
        ]
    }
    response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=body)
    return response.json()["choices"][0]["message"]["content"]


# ============ GENERATE IMAGE ============
def generate_image(topic_type, topic, caption):
    print("🖼️ Generating infographic image with GPT-4o...")


    # First generate a smart image prompt based on the caption
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }


    prompt_body = {
        "model": "gpt-4o",
        "messages": [
            {
                "role": "user",
                "content": f"""Create a DALL-E image generation prompt for a LinkedIn infographic post.


Topic type: {topic_type}
Topic: {topic}
Caption summary: {caption[:200]}


The image must be:
- Clean infographic style with dark background (deep navy #0a0f1e)
- Bright accent colors: electric blue (#00d4ff) and neon green (#00ff88)
- Bold, large, clearly readable text as the centerpiece
- 1-2 powerful stats or key phrases from the topic displayed prominently  
- Modern data visualization elements (charts, percentages, icons)
- Professional LinkedIn-ready design
- NO people or faces
- High contrast, mobile readable


Return ONLY the image generation prompt, nothing else."""
            }
        ]
    }


    prompt_response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=prompt_body)
    image_prompt = prompt_response.json()["choices"][0]["message"]["content"]


    # Generate image
    image_body = {
        "model": "dall-e-3",
        "prompt": image_prompt,
        "n": 1,
        "size": "1024x1024",
        "quality": "hd",
        "response_format": "url"
    }


    image_response = requests.post("https://api.openai.com/v1/images/generations", headers=headers, json=image_body)
    image_url = image_response.json()["data"][0]["url"]
    print("✅ Image generated!")


    # Download image bytes
    img_bytes = requests.get(image_url).content
    return img_bytes


# ============ UPLOAD IMAGE TO LINKEDIN ============
def upload_image_to_linkedin(image_bytes):
    print("📤 Uploading image to LinkedIn...")
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0"
    }


    register_body = {
        "registerUploadRequest": {
            "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"],
            "owner": f"urn:li:person:{LINKEDIN_USER_ID}",
            "serviceRelationships": [
                {
                    "relationshipType": "OWNER",
                    "identifier": "urn:li:userGeneratedContent"
                }
            ]
        }
    }


    register_response = requests.post(
        "https://api.linkedin.com/v2/assets?action=registerUpload",
        headers=headers,
        json=register_body
    )
    register_data = register_response.json()
    upload_url = register_data["value"]["uploadMechanism"]["com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"]["uploadUrl"]
    asset = register_data["value"]["asset"]


    upload_headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/octet-stream"
    }
    requests.put(upload_url, headers=upload_headers, data=image_bytes)
    print("✅ Image uploaded!")
    return asset


# ============ POST TO LINKEDIN ============
def post_to_linkedin(caption, asset):
    print("🚀 Publishing to LinkedIn...")
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0"
    }


    post_data = {
        "author": f"urn:li:person:{LINKEDIN_USER_ID}",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": caption},
                "shareMediaCategory": "IMAGE",
                "media": [
                    {
                        "status": "READY",
                        "description": {"text": "Tech Insight"},
                        "media": asset,
                        "title": {"text": "Tech Insight"}
                    }
                ]
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }


    response = requests.post(
        "https://api.linkedin.com/v2/ugcPosts",
        headers=headers,
        json=post_data
    )
    return response.status_code, response.json()


# ============ FULL POST FLOW ============
def run_post():
    # Pick unused topic
    available = [t for t in TOPICS if t not in USED_TOPICS]
    if not available:
        USED_TOPICS.clear()
        available = TOPICS


    topic_type, topic = random.choice(available)
    USED_TOPICS.append((topic_type, topic))


    print(f"\n{'='*60}")
    print(f"⏰ Post triggered at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print(f"📌 Type: {topic_type.upper()}")
    print(f"💡 Topic: {topic}")
    print(f"{'='*60}\n")


    try:
        caption = generate_caption(topic_type, topic)
        print(f"\n📄 Caption:\n{caption}\n")


        image_bytes = generate_image(topic_type, topic, caption)
        asset = upload_image_to_linkedin(image_bytes)
        status, result = post_to_linkedin(caption, asset)


        if status == 201:
            print(f"\n🎉 POST LIVE ON LINKEDIN! Total posts this session: {len(USED_TOPICS)}")
        else:
            print(f"\n❌ LinkedIn Error {status}: {result}")


    except Exception as e:
        print(f"\n❌ Error during post: {str(e)}")


# ============ SCHEDULER ============
print("🤖 LinkedIn Auto-Poster Started!")
print(f"📅 Schedule: 8:30 AM IST & 6:30 PM IST daily")
print(f"🌍 Running on UTC — Morning: {MORNING_POST_TIME} UTC | Evening: {EVENING_POST_TIME} UTC")
print(f"📦 Topic bank loaded: {len(TOPICS)} topics across {len(FRAMEWORKS)} frameworks")
print("\n✅ System is live. Running 24/7 on Railway.\n")


schedule.every().day.at(MORNING_POST_TIME).do(run_post)
schedule.every().day.at(EVENING_POST_TIME).do(run_post)


# Keep alive
while True:
    schedule.run_pending()
    time.sleep(60)