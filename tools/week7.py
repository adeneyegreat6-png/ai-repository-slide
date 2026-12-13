#!/usr/bin/env python3
import sys, os, io, json
sys.path.insert(0, "/home/claude/ai-repository-slide/tools")
from core import cover_slide, body_slide, tool_slide, cta_slide, build_background
import cairosvg
from PIL import Image

W, H = 1080, 1350
ROOT = "/home/claude/ai-repository-slide/slides"
PILLS = ["Save this post", "Comment the number (01–04)", "Send it to a friend"]
PL = "TRY THIS PROMPT"

def B(n, head, sub, prompt, label=PL, kick=None):
    return ("body", n, head, sub, label, prompt, kick)

def T(n, name, letter, accent, best, bullets):
    return ("tool", n, name, letter, accent, best, bullets)

def build(c):
    s = [("01_cover", cover_slide(0, c["kicker"], c["head"], c["sub"]))]
    for i, sp in enumerate(c["slides"], start=1):
        n = f"{i:02d}"
        if sp[0] == "body":
            _, _, head, sub, label, prompt, kick = sp
            k = kick or f"{c['unit']} {n}"
            s.append((f"{i+1:02d}_{c['unit'].lower()}{n}", body_slide(i, k, n, head, sub, label, prompt)))
        else:
            _, _, name, letter, accent, best, bullets = sp
            s.append((f"{i+1:02d}_tool{n}", tool_slide(i, f"{c['unit']} {n}", n, name, letter, accent, best, bullets)))
    s.append(("06_cta", cta_slide(5, "YOUR MOVE", c["cta_head"], c["cta_sub"], PILLS)))
    return s

C = []
TRY = "TRY IT YOURSELF"
def add(id, date, time, unit, kicker, head, sub, slides, cta_head, cta_sub, hook, items, ask, tags, tip):
    C.append(dict(id=id, date=date, time=time, unit=unit, kicker=kicker, head=head, sub=sub, slides=slides,
                  cta_head=cta_head, cta_sub=cta_sub, hook=hook, items=items, ask=ask, tags=tags, tip=tip))
PA, CO, TO = "PRACTICAL AI", "AI CONCEPTS", "AI TOOLS"

add("j1a","2026-12-21","08:00","TASK",PA,["Write Thank-You","Notes With AI"],
 ["Four prompts for warm, honest words."],
 [B("01",["Say What","Happened"],["Name the gift or the help."],
    ["\"I want to thank [person] for [what they","did]. Ask me 3 questions to get specific.\""]),
  B("02",["Add A","Personal Touch"],["Mention how it helped you."],
    ["\"Help me add one real detail about how this","made a difference to me: [detail].\""]),
  B("03",["Match The","Tone"],["Formal, friendly or heartfelt."],
    ["\"Write this note in a warm, simple tone, in","under 80 words, using only my facts.\""]),
  B("04",["Trim And","Polish"],["Keep it short and sincere."],
    ["\"Shorten this note, keep it sincere and cut","any clichés: [paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before you write your notes —","then send it to someone who","puts them off."],
 "A thank-you note does not need to be long. It needs to be specific. Here is how AI can help you start.",
 ["Say what happened","Add a personal touch","Match the tone","Trim and polish"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #ThankYou #Writing #AIForBeginners",
 "Bonus tip: Write the first sentence yourself, in your own words, before asking AI for help. A note that starts with your voice usually sounds the most genuine.")

add("j1b","2026-12-21","18:00","TOOL",TO,["4 AI Tools For","Social Media","Scheduling"],
 ["Plan your posts once and stay","consistent."],
 [T("01","Buffer","B","#3bbfad",["Simple scheduling for","small teams"],
    ["Plan and queue posts in one place","Offers some AI-assisted features","Features can depend on your plan"]),
  T("02","Hootsuite","H","#f0a04b",["Managing several","accounts together"],
    ["Built for larger social media workflows","Offers some AI-assisted features","Check the plans before you commit"]),
  T("03","Later","L","#8e7cf0",["Visual planning for","image-led brands"],
    ["Plan a visual content calendar","Offers some AI-assisted features","Features can depend on your plan"]),
  T("04","Metricool","M","#4a90e2",["Scheduling with","analytics included"],
    ["Combines planning and reporting","Offers some AI-assisted features","Try the basics before you commit"])],
 ["Which One Will","You Test First?"],["Save this before you plan your posts —","then send it to someone who","posts every day."],
 "Posting every day is easier with a plan. Here are four tools that can help you schedule it.",
 ["Buffer","Hootsuite","Later","Metricool"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #SocialMedia #ContentPlanning #AIForBeginners",
 "Bonus tip: Look at your last ten posts and find the two that people engaged with most. Use those two as the pattern for next week's schedule.")

add("j2a","2026-12-22","08:00","CONCEPT",CO,["What Is AI","Alignment?"],
 ["Making AI do what people actually","want."],
 [B("01",["The Goal","Behind It"],["AI that follows human intentions."],
    ["\"Explain AI alignment in simple terms with","one everyday example.\""],label=TRY),
  B("02",["Why It Is","Hard"],["Instructions can be misread."],
    ["\"Explain why it is hard to tell an AI exactly","what we want, in simple terms.\""],label=TRY),
  B("03",["Human Feedback","Helps"],["People guide the training."],
    ["\"Explain in simple terms how human feedback","can guide an AI model's behavior.\""],label=TRY),
  B("04",["It Is Still","Being Studied"],["No single fix yet."],
    ["\"Explain why AI alignment is still an open","research area. Keep it simple.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","follows AI news."],
 "You may hear the word alignment in AI news. Here is what it means, in plain language.",
 ["The goal behind it","Why it is hard","Human feedback helps","It is still being studied"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #AIAlignment #AIExplained #AIForBeginners",
 "Bonus tip: Be clear about what you want in every prompt, including what a good answer looks like. It is a small version of the same challenge researchers work on.")

add("j2b","2026-12-22","18:00","TASK",PA,["Set Goals For","The New Year"],
 ["Four prompts to plan a year you can","keep."],
 [B("01",["Look","Back First"],["Learn from the year behind you."],
    ["\"Ask me 6 questions to review what worked and","what did not this year: [context].\""]),
  B("02",["Choose A","Few Goals"],["Fewer goals, more focus."],
    ["\"Help me pick 3 goals for next year from","this list: [paste]. Ask what matters most.\""]),
  B("03",["Break Them","Down"],["Turn each goal into steps."],
    ["\"Break this goal into monthly steps I can","check: [goal].\""]),
  B("04",["Plan Your","Check-Ins"],["Review progress on a schedule."],
    ["\"Suggest a simple monthly check-in with 4","questions to track my goals.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before the new year —","then send it to someone who","loves a fresh start."],
 "A goal without a plan is a wish. Here is how AI can help you set goals you can keep.",
 ["Look back first","Choose a few goals","Break them down","Plan your check-ins"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #NewYearGoals #Planning #AIForBeginners",
 "Bonus tip: Put the first small step of each goal in your calendar this week. A goal with a date attached is much easier to start.")

add("j3a","2026-12-23","08:00","TASK",PA,["Give Better","Feedback With AI"],
 ["Four prompts for feedback people can","use."],
 [B("01",["Be Clear On","The Goal"],["What should change?"],
    ["\"I need to give feedback on [situation]. Ask","me 4 questions to clarify my goal.\""]),
  B("02",["Use Real","Examples"],["Specific beats vague."],
    ["\"Help me turn this vague comment into one","specific example: [paste].\""]),
  B("03",["Keep It","Kind"],["Honest without being harsh."],
    ["\"Rewrite this feedback to be kind, direct","and respectful: [paste].\""]),
  B("04",["Plan The","Follow-Up"],["Agree on a next step."],
    ["\"Suggest 3 questions to ask after giving","feedback, to agree on next steps.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your next talk —","then send it to someone who","manages people."],
 "Good feedback helps people grow. Here is how AI can help you say it clearly and kindly.",
 ["Be clear on the goal","Use real examples","Keep it kind","Plan the follow-up"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #Feedback #Leadership #AIForBeginners",
 "Bonus tip: Give your feedback in person or on a call when you can, and use the written draft only as preparation. Tone is easier to read in a conversation.")

add("j3b","2026-12-23","18:00","TOOL",TO,["4 AI Tools For","Job Hunting"],
 ["Search, track and apply with less","stress."],
 [T("01","LinkedIn","L","#4a90e2",["Searching jobs and","building a network"],
    ["Widely used for professional networking","Offers some AI-assisted features","Features can depend on your plan"]),
  T("02","Indeed","I","#3bbfad",["Browsing a wide range","of job listings"],
    ["Large job board with many listings","Lets you save and track searches","Features can depend on your account"]),
  T("03","Teal","T","#8e7cf0",["Organizing your job","search"],
    ["Helps track applications in one place","Offers some AI-assisted features","Check the plans before you commit"]),
  T("04","Huntr","H","#f0a04b",["Tracking applications","step by step"],
    ["A board for tracking each application","Offers some AI-assisted features","Try the basics before you commit"])],
 ["Which One Will","You Test First?"],["Save this before your next search —","then send it to someone who","is job hunting."],
 "Job hunting is a project. Here are four tools that can help you stay organized.",
 ["LinkedIn","Indeed","Teal","Huntr"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #JobSearch #CareerTips #AIForBeginners",
 "Bonus tip: Keep a short list of your three strongest achievements and adjust it to each application. It saves time without sounding generic.")

add("j4a","2026-12-24","08:00","CONCEPT",CO,["What Is Natural","Language","Processing?"],
 ["How computers work with human","language."],
 [B("01",["Computers And","Words"],["Teaching machines to read and write."],
    ["\"Explain natural language processing in","simple terms with an everyday example.\""],label=TRY),
  B("02",["Where You","See It"],["Search, translation, voice."],
    ["\"List everyday tools that use natural language","processing and what each one does.\""],label=TRY),
  B("03",["Why Language","Is Hard"],["Meaning depends on context."],
    ["\"Explain why human language is hard for","computers to understand, simply.\""],label=TRY),
  B("04",["How It Links","To Chatbots"],["Modern chatbots build on it."],
    ["\"Explain how natural language processing","relates to AI chatbots. Keep it simple.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","uses voice assistants."],
 "Every time you talk to a chatbot, this idea is at work. Here it is in plain language.",
 ["Computers and words","Where you see it","Why language is hard","How it links to chatbots"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #NLP #AIExplained #AIForBeginners",
 "Bonus tip: Next time a voice assistant misunderstands you, rephrase with fewer words and a clearer subject. Notice how small changes in wording change the result.")

add("j4b","2026-12-24","18:00","TASK",PA,["Review Your Year","With AI"],
 ["Four prompts to look back with","purpose."],
 [B("01",["List Your","Wins"],["Start with what went well."],
    ["\"Ask me 6 questions to help me list my wins","this year, big and small.\""]),
  B("02",["Find The","Lessons"],["What would you do differently?"],
    ["\"Help me turn these setbacks into lessons,","without judging myself: [paste].\""]),
  B("03",["Spot The","Patterns"],["What kept repeating?"],
    ["\"Here are my notes from this year: [paste].","What patterns do you notice?\""]),
  B("04",["Choose What","To Carry On"],["Keep, stop and start."],
    ["\"Help me sort my year into: keep, stop and","start for next year: [paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this for a quiet moment —","then send it to someone who","likes to reflect."],
 "The end of the year is a good moment to look back. Here is how AI can help you do it well.",
 ["List your wins","Find the lessons","Spot the patterns","Choose what to carry on"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #YearInReview #Reflection #AIForBeginners",
 "Bonus tip: Write your own three-line summary of the year before using AI. Your first impression is worth keeping, and the prompts can then add to it.")

add("j5a","2026-12-25","08:00","TOOL",TO,["4 AI Tools For","Scheduling And","Your Calendar"],
 ["Protect your time and book meetings","faster."],
 [T("01","Google Calendar","G","#4a90e2",["Everyday scheduling","for most people"],
    ["Easy to share and update","Works across browser and phone","Features can depend on your account"]),
  T("02","Calendly","C","#3bbfad",["Letting others book","time with you"],
    ["Share a link instead of emailing back and forth","Helps avoid double bookings","Features can depend on your plan"]),
  T("03","Reclaim","R","#8e7cf0",["Protecting time for","focused work"],
    ["Works alongside your existing calendar","Offers some AI-assisted features","Check the plans before you commit"]),
  T("04","Motion","M","#f0a04b",["Planning tasks and","meetings together"],
    ["Combines a to-do list with a calendar","Offers some AI-assisted features","Try the basics before you commit"])],
 ["Which One Will","You Test First?"],["Save this before you plan your week —","then send it to someone with a","packed calendar."],
 "A calendar should work for you. Here are four tools to help you manage your time.",
 ["Google Calendar","Calendly","Reclaim","Motion"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #TimeManagement #Productivity #AIForBeginners",
 "Bonus tip: Block time for your most important task before you let others book your day. A calendar fills up quickly if you leave it open.")

add("j5b","2026-12-25","18:00","TASK",PA,["Start A","Newsletter","With AI"],
 ["Four prompts to go from idea to first","issue."],
 [B("01",["Pick Your","Topic"],["Choose what you can write about."],
    ["\"Ask me 5 questions to find a newsletter","topic I could write about weekly.\""]),
  B("02",["Know Your","Reader"],["Write for one person."],
    ["\"Help me describe my ideal reader and what","they want from my newsletter: [topic].\""]),
  B("03",["Plan Your","First Issues"],["Three ideas to start."],
    ["\"Suggest 5 topics for my first issues and a","simple structure for each.\""]),
  B("04",["Draft And","Edit"],["Keep your own voice."],
    ["\"Edit this draft for clarity, keep my voice","and do not add new facts: [paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before you hit send —","then send it to someone with","something to say."],
 "A newsletter starts with one reader and one useful idea. Here is how AI can help you begin.",
 ["Pick your topic","Know your reader","Plan your first issues","Draft and edit"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #Newsletter #Writing #AIForBeginners",
 "Bonus tip: Decide a realistic publishing rhythm before you write the first issue. A smaller schedule you can keep beats a bigger one you drop.")

add("j6a","2026-12-26","08:00","CONCEPT",CO,["What Is","Overfitting?"],
 ["When a model memorizes instead of","learns."],
 [B("01",["Memorizing The","Examples"],["Great on practice, weak on new."],
    ["\"Explain overfitting in machine learning in","simple terms with a study analogy.\""],label=TRY),
  B("02",["Why It","Happens"],["Too complex, too little data."],
    ["\"Explain why a model can overfit, in simple","terms. Avoid maths.\""],label=TRY),
  B("03",["How To","Spot It"],["Test on data it has not seen."],
    ["\"Explain how people check if a model is","overfitting, in simple terms.\""],label=TRY),
  B("04",["How To","Reduce It"],["More data, simpler models."],
    ["\"List simple ways to reduce overfitting and","explain each in one sentence.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","is learning data."],
 "A model can score perfectly on practice and still fail in real life. Here is why.",
 ["Memorizing the examples","Why it happens","How to spot it","How to reduce it"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #Overfitting #MachineLearning #AIForBeginners",
 "Bonus tip: Think of a student who memorizes past exam answers and struggles with new questions. If you remember that picture, you remember the concept.")

add("j6b","2026-12-26","18:00","TASK",PA,["Write A Simple","Business Plan"],
 ["Four prompts to turn an idea into a","plan."],
 [B("01",["Describe The","Idea"],["Who is it for and why?"],
    ["\"My business idea is [idea]. Ask me 6","questions to sharpen it.\""]),
  B("02",["Know Your","Customer"],["Be specific about who."],
    ["\"Help me describe my ideal customer and the","problem I solve for them: [idea].\""]),
  B("03",["Outline","The Basics"],["Offer, price and how you reach people."],
    ["\"Outline a one-page business plan for [idea]","with headings I can fill in myself.\""]),
  B("04",["List Your","Risks"],["Plan for what could go wrong."],
    ["\"List 5 risks for [idea] and one simple way","to reduce each.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before you start —","then send it to someone with a","business idea."],
 "A plan makes an idea feel real. Here is how AI can help you get it onto one page.",
 ["Describe the idea","Know your customer","Outline the basics","List your risks"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #BusinessPlan #Entrepreneurship #AIForBeginners",
 "Bonus tip: Talk to three real potential customers before you finalize anything. AI can organize your plan, but only people can tell you if they want it.")

add("j7a","2026-12-27","08:00","CONCEPT",CO,["What Is","Synthetic Data?"],
 ["Data created to train and test AI."],
 [B("01",["Data That Is","Made, Not Found"],["Generated instead of collected."],
    ["\"Explain synthetic data in simple terms with","an everyday example.\""],label=TRY),
  B("02",["Why People","Use It"],["Privacy and missing examples."],
    ["\"Explain why teams use synthetic data for","training AI models, in simple terms.\""],label=TRY),
  B("03",["The","Limits"],["It can copy flaws from the original."],
    ["\"Explain the limits and risks of using","synthetic data. Keep it simple.\""],label=TRY),
  B("04",["Check The","Quality"],["Real-world testing still matters."],
    ["\"Explain why models trained on synthetic data","still need real-world testing.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","follows AI news."],
 "Not all AI training data comes from the real world. Here is what synthetic data is.",
 ["Data that is made, not found","Why people use it","The limits","Check the quality"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #SyntheticData #AIExplained #AIForBeginners",
 "Bonus tip: When you see a claim about AI performance, ask whether it was tested on real examples or only on generated ones. That one question tells you a lot.")

add("j7b","2026-12-27","18:00","TOOL",TO,["4 AI Tools For","Customer Service"],
 ["Answer faster without losing the","human touch."],
 [T("01","Intercom","I","#4a90e2",["Chat with customers","on your website"],
    ["Built around customer messaging","Offers some AI-assisted features","Check the plans before you commit"]),
  T("02","Zendesk","Z","#3bbfad",["Managing support","requests"],
    ["Organizes requests in one place","Offers some AI-assisted features","Features can depend on your plan"]),
  T("03","Freshdesk","F","#f0a04b",["Support for small","and growing teams"],
    ["Helps teams share and track requests","Offers some AI-assisted features","Check the plans before you commit"]),
  T("04","Tidio","T","#8e7cf0",["Simple chat for","small websites"],
    ["Adds live chat to a website","Offers some AI-assisted features","Try the basics before you commit"])],
 ["Which One Will","You Test First?"],["Save this before your next launch —","then send it to someone who","runs a small business."],
 "Customers remember how quickly you reply. Here are four tools that can help you respond.",
 ["Intercom","Zendesk","Freshdesk","Tidio"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #CustomerService #SmallBusiness #AIForBeginners",
 "Bonus tip: Read AI-suggested replies before they go out and check that the policy details are correct. Customers trust a reply more when it is accurate.")

def fb_caption(c):
    lines = [c["hook"], "", ]
    for i, t in enumerate(c["items"], 1):
        lines.append(f"0{i} | {t}")
    lines += ["", "Save this and send it to someone who needs it.", "", c["ask"], "", c["tags"]]
    return "\n".join(lines)

def li_caption(c):
    lines = [c["hook"], "", "In this carousel:"]
    for t in c["items"]:
        lines.append(f"→ {t}")
    lines += ["", "Save it for later and share it with someone on your team.", "",
              c["ask"].replace(" 👇", "").replace("Comment the number", "Tell me which number in the comments") if False else
              c["ask"].replace(" 👇", ""),
              "", " ".join(c["tags"].split()[:4])]
    return "\n".join(lines)


if __name__ == "__main__":
    only = sys.argv[1:]
    bg = build_background()
    manifest = []
    for c in C:
        if only and c["id"] not in only:
            continue
        d = f"{ROOT}/{c['date']}_{c['time'].replace(':','')}_{c['id']}"
        os.makedirs(d, exist_ok=True)
        for name, svg in build(c):
            png = cairosvg.svg2png(bytestring=svg.encode(), output_width=W, output_height=H)
            layer = Image.open(io.BytesIO(png)).convert("RGBA")
            Image.alpha_composite(bg.copy(), layer).convert("RGB").save(f"{d}/{name}.png", optimize=True)
        open(f"{d}/caption_facebook.txt", "w").write(fb_caption(c))
        open(f"{d}/caption_linkedin.txt", "w").write(li_caption(c))
        manifest.append({"id": c["id"], "date": c["date"], "time": c["time"], "dir": os.path.basename(d)})
        print("rendered", c["id"])
    json.dump(manifest, open("/tmp/claude-0/-home-claude/d516b2b5-d2b0-5d9f-ba16-b18bfb694d19/scratchpad/manifest7.json", "w"), indent=1)
