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
add("h1a","2026-12-07","08:00","TASK",PA,["Write A Strong","Cover Letter"],
 ["Four prompts to show why you fit the","role."],
 [B("01",["Read The","Job Post"],["Find what they really want."],
    ["\"Here is a job post: [paste]. List the 5","skills and qualities it asks for most.\""]),
  B("02",["Match Your","Experience"],["Link your past work to their needs."],
    ["\"Here is my experience: [paste]. Match it","to the job post. Use only facts I give.\""]),
  B("03",["Draft The","Opening"],["Start with a clear first line."],
    ["\"Write 3 opening paragraphs for my cover","letter, each under 60 words, plain tone.\""]),
  B("04",["Tighten And","Check"],["Cut filler, keep it honest."],
    ["\"Shorten this cover letter to 250 words and","flag any claim I should double-check:","[paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before you apply —","then send it to someone job","hunting."],
 "A cover letter has one job: to show you read the role and fit it. Here is how AI can help.",
 ["Read the job post","Match your experience","Draft the opening","Tighten and check"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #CoverLetter #JobSearch #AIForBeginners",
 "Bonus tip: Add the company name and one specific reason you want that role before you send. A generic letter is easy to spot, and only you know the real reason.")

add("h1b","2026-12-07","18:00","TOOL",TO,["4 AI Tools For","Translation"],
 ["Move between languages with less","effort."],
 [T("01","DeepL","D","#4a90e2",["Natural-sounding","translations"],
    ["Translates text and documents","Often praised for a natural style","Supports many common languages"]),
  T("02","Google Translate","G","#3bbfad",["Quick translation","on any device"],
    ["Available on the web and on phones","Handles text, web pages and speech","Handy for quick, everyday needs"]),
  T("03","Microsoft Translator","M","#f0a04b",["Translation inside","Microsoft tools"],
    ["Translates text and conversations","Fits an existing Microsoft setup","Supports many common languages"]),
  T("04","ChatGPT","C","#8e7cf0",["Translating with","tone and context"],
    ["Ask it to match a formal or casual tone","Can explain why it chose certain words","Check important text with a native speaker"])],
 ["Which One Will","You Test First?"],["Save this before you travel or write —","then send it to someone who","works across languages."],
 "Language should not be a wall. Here are four tools that help you get across it.",
 ["DeepL","Google Translate","Microsoft Translator","ChatGPT"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #Translation #Languages #AIForBeginners",
 "Bonus tip: Translate your result back into your own language and compare it with the original. If the meaning shifted, rewrite the sentence in simpler words and try again.")

add("h2a","2026-12-08","08:00","CONCEPT",CO,["What Is A Large","Language Model?"],
 ["The technology behind most AI chatbots."],
 [B("01",["Trained On","Lots Of Text"],["It learns patterns in language."],
    ["\"Explain what a large language model is in","simple terms with one everyday example.\""],label=TRY),
  B("02",["Predicts The","Next Word"],["Word by word, it builds a reply."],
    ["\"Show how a language model might predict","the next word in: 'The cat sat on the'.\""],label=TRY),
  B("03",["Responds To","Your Prompt"],["What you ask shapes what you get."],
    ["\"Give me one vague prompt and one clear","prompt on the same topic, then compare.\""],label=TRY),
  B("04",["Fluent, But","Not Always Right"],["Sounding sure is not being correct."],
    ["\"Why can a language model sound confident","and still be wrong? Give an example.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","uses chatbots."],
 "You use one every time you chat with an AI. Here is what a large language model really is.",
 ["Trained on lots of text","Predicts the next word","Responds to your prompt","Fluent, but not always right"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #LLM #AIExplained #AIForBeginners",
 "Bonus tip: A clear, specific prompt gives the model better material to work with. Add who the answer is for and what format you want.")

add("h2b","2026-12-08","18:00","TASK",PA,["Plan A Small","Event With AI"],
 ["Four prompts for a calmer countdown."],
 [B("01",["Set The","Goal"],["Know what a good event looks like."],
    ["\"I am planning [event] for [number] people.","Ask me 5 questions to clarify the goal.\""]),
  B("02",["Build A","Timeline"],["Work backwards from the date."],
    ["\"The event is on [date]. Create a week-by-","week checklist working backwards.\""]),
  B("03",["Write The","Invite"],["Clear, friendly, complete."],
    ["\"Write a short invite for [event]. Include","date, place and how to reply: [details].\""]),
  B("04",["Plan The","Day Itself"],["A simple run of show."],
    ["\"Create an hour-by-hour plan for the day of","the event, with a backup if things run late.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your next event —","then send it to someone who ends","up organizing everything."],
 "A good event is mostly good planning. Let AI handle the lists so you can enjoy the day.",
 ["Set the goal","Build a timeline","Write the invite","Plan the day itself"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #EventPlanning #Organization #AIForBeginners",
 "Bonus tip: Confirm dates, venues, and bookings directly with the people involved. AI can draft the plan, but it cannot check what is actually available.")

add("h3a","2026-12-09","08:00","TASK",PA,["Write Product","Descriptions"],
 ["Four prompts for listings that sell."],
 [B("01",["List The","Features"],["Start with facts, not adjectives."],
    ["\"Here are my product details: [paste]. List","the key features in plain language.\""]),
  B("02",["Turn Features","Into Benefits"],["Say what it does for the buyer."],
    ["\"For each feature, explain the benefit to","the customer in one short sentence.\""]),
  B("03",["Match Your","Brand Voice"],["Sound like you."],
    ["\"Write a 60-word description in a [warm,","simple] tone using only the facts above.\""]),
  B("04",["Make Short","Versions"],["For titles, ads, and captions."],
    ["\"Turn this description into a 10-word title","and a 20-word social caption: [paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your next listing —","then send it to a small business","owner."],
 "A good product description answers one question: why should I buy this? Here is how to write it faster.",
 ["List the features","Turn features into benefits","Match your brand voice","Make short versions"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #SmallBusiness #Copywriting #AIForBeginners",
 "Bonus tip: Check every claim the AI writes about your product, such as materials or sizes, against the real item before you publish.")

add("h3b","2026-12-09","18:00","TOOL",TO,["4 AI Tools For","Project Planning"],
 ["Keep tasks, deadlines and teams in","one place."],
 [T("01","Asana","A","#f0a04b",["Team tasks and","project tracking"],
    ["Organizes tasks, owners and deadlines","Offers some AI-assisted features","Suits teams of different sizes"]),
  T("02","ClickUp","C","#8e7cf0",["All-in-one work","management"],
    ["Combines tasks, docs and views","Offers some AI-assisted features","Flexible, with many settings to learn"]),
  T("03","Notion","N","#3bbfad",["Notes, tasks and","planning together"],
    ["Mixes documents with simple databases","Offers some AI-assisted features","Works for personal and team use"]),
  T("04","Trello","T","#4a90e2",["Simple boards for","visual planning"],
    ["Cards move across lists on a board","Easy to pick up quickly","A light way to start planning"])],
 ["Which One Will","You Test First?"],["Save this before your next project —","then send it to a team lead or","a busy planner."],
 "A good plan lives somewhere everyone can see it. Here are four tools to try.",
 ["Asana","ClickUp","Notion","Trello"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #ProjectManagement #Productivity #AIForBeginners",
 "Bonus tip: Start with one real project and three columns: to do, doing, done. Add features only when the simple version stops working.")

add("h4a","2026-12-10","08:00","CONCEPT",CO,["What Is","Machine Learning?"],
 ["How computers learn patterns from","examples."],
 [B("01",["Learning From","Examples"],["Not written rule by rule."],
    ["\"Explain machine learning in simple terms","with one everyday example, like spam filters.\""],label=TRY),
  B("02",["Training Data","Matters"],["Better examples, better results."],
    ["\"Explain why the quality of training data","affects what a model learns.\""],label=TRY),
  B("03",["Predictions,","Not Certainty"],["It finds likely answers."],
    ["\"Explain why a machine learning model gives","likely answers, not guaranteed ones.\""],label=TRY),
  B("04",["Part Of","Wider AI"],["One approach among several."],
    ["\"Explain how machine learning relates to AI","and to deep learning in simple terms.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","wants the basics."],
 "It sits behind recommendations, spam filters, and chatbots. Here is the idea in four steps.",
 ["Learning from examples","Training data matters","Predictions, not certainty","Part of wider AI"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #MachineLearning #AIExplained #AIForBeginners",
 "Bonus tip: Next time an app recommends something, ask yourself what past examples it may have learned from. It turns an abstract idea into something you can picture.")

add("h4b","2026-12-10","18:00","TASK",PA,["Build A Daily","Habit With AI"],
 ["Four prompts to make a habit stick."],
 [B("01",["Pick One","Small Habit"],["Start smaller than you think."],
    ["\"I want to [goal]. Suggest 3 tiny habits I","could start with, each under 5 minutes.\""]),
  B("02",["Attach It To","Your Day"],["Link it to something you already do."],
    ["\"My daily routine is: [list]. Suggest where","a new habit fits best and why.\""]),
  B("03",["Plan For","Bad Days"],["Decide in advance what to do."],
    ["\"What might stop me from [habit]? Give a","simple backup plan for each obstacle.\""]),
  B("04",["Track And","Adjust"],["Review once a week."],
    ["\"Create a simple 4-question weekly review","to see if my habit is working.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before you start —","then send it to someone who","wants a fresh start."],
 "Habits rarely fail because of willpower. They fail because the plan is too big.",
 ["Pick one small habit","Attach it to your day","Plan for bad days","Track and adjust"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #Habits #Productivity #AIForBeginners",
 "Bonus tip: Choose a habit so small you cannot say no, such as two minutes. You can always do more once it has become automatic.")

add("h5a","2026-12-11","08:00","TOOL",TO,["4 AI Tools For","Research Papers"],
 ["Find, read and understand studies","faster."],
 [T("01","Elicit","E","#3bbfad",["Finding relevant","academic papers"],
    ["Helps you search for research papers","Can summarize findings across studies","Verify details in the original paper"]),
  T("02","Consensus","C","#4a90e2",["Answers drawn from","research"],
    ["Searches scientific literature","Shows which papers support an answer","Open the sources before you rely on them"]),
  T("03","Semantic Scholar","S","#8e7cf0",["Searching academic","literature"],
    ["A search tool for academic papers","Shows citations and related work","Good for exploring a new topic"]),
  T("04","NotebookLM","N","#f0a04b",["Chatting with your","own documents"],
    ["Upload your own sources to ask about","Answers are based on what you add","Check quotes against the originals"])],
 ["Which One Will","You Test First?"],["Save this before your next essay —","then send it to a student or","a researcher."],
 "Reading papers takes time. These four tools help you find and understand them. Always read the source.",
 ["Elicit","Consensus","Semantic Scholar","NotebookLM"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #Research #Students #AIForBeginners",
 "Bonus tip: Use these tools to decide which papers deserve a full read, then read the abstract, methods, and conclusion of those few yourself.")

add("h5b","2026-12-11","18:00","TASK",PA,["Reply To Customers","Faster With AI"],
 ["Four prompts for clear, kind replies."],
 [B("01",["Read The","Message"],["Understand what they really need."],
    ["\"Here is a customer message: [paste].","What is the problem and how do they feel?\""]),
  B("02",["Draft A","Reply"],["Friendly and clear."],
    ["\"Write a polite reply that fixes the issue.","Keep it under 100 words: [details].\""]),
  B("03",["Handle Complaints","Calmly"],["Acknowledge first, then help."],
    ["\"Rewrite this reply to sound calm and","empathetic without making promises: [paste].\""]),
  B("04",["Build A Reply","Template"],["Save common answers."],
    ["\"Turn these 5 repeated questions into","reusable reply templates: [paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your next inbox rush —","then send it to someone who","serves customers."],
 "Customers remember how you replied, not just what you said. Reply faster without losing the human touch.",
 ["Read the message","Draft a reply","Handle complaints calmly","Build a reply template"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #CustomerService #SmallBusiness #AIForBeginners",
 "Bonus tip: Never paste customers' personal details into an AI tool. Remove names, addresses, and order numbers first, then add them back yourself.")

add("h6a","2026-12-12","08:00","CONCEPT",CO,["What Are","Embeddings?"],
 ["How AI turns meaning into numbers."],
 [B("01",["Meaning As","Numbers"],["Words become lists of numbers."],
    ["\"Explain what an embedding is in simple terms","with one everyday analogy.\""],label=TRY),
  B("02",["Similar Things","Sit Close"],["Close numbers, close meaning."],
    ["\"Explain why 'dog' and 'puppy' have similar","embeddings, unlike 'dog' and 'tax'.\""],label=TRY),
  B("03",["Search By","Meaning"],["Find ideas, not just exact words."],
    ["\"Explain how embeddings help a search tool","find results by meaning, not keywords.\""],label=TRY),
  B("04",["A Building","Block"],["Used inside many AI tools."],
    ["\"Explain how embeddings connect to tools","like document search and recommendations.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","wants the basics."],
 "You will not see them, but they help many AI tools understand what you mean. Here is the idea.",
 ["Meaning as numbers","Similar things sit close","Search by meaning","A building block"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #Embeddings #AIExplained #AIForBeginners",
 "Bonus tip: When you search an AI-powered tool, try typing a full question instead of two keywords. Tools that search by meaning often respond better to natural phrasing.")

add("h6b","2026-12-12","18:00","TASK",PA,["Write A Short","Speech With AI"],
 ["Four prompts for words you can say","with ease."],
 [B("01",["Know The","Occasion"],["Who is listening and why."],
    ["\"I am giving a speech at [occasion]. Ask me","5 questions about the audience and mood.\""]),
  B("02",["Find Your","Opening"],["Start with a story or a thank you."],
    ["\"Suggest 3 openings for a 2-minute speech","about [topic], from warm to funny.\""]),
  B("03",["Shape The","Middle"],["Build around one clear message."],
    ["\"Turn these points into a 2-minute speech","with one clear message: [paste].\""]),
  B("04",["Speak It","Aloud"],["Make it sound natural."],
    ["\"Rewrite my speech so it sounds natural","when spoken, with short sentences: [paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before the big day —","then send it to someone who","has to say a few words."],
 "A short speech is easier to give than to write. Here is how AI can help you find the words.",
 ["Know the occasion","Find your opening","Shape the middle","Speak it aloud"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #Speeches #Communication #AIForBeginners",
 "Bonus tip: Add one real memory or detail only you could include. It is the line people will remember, and AI cannot supply it.")

add("h7a","2026-12-13","08:00","TOOL",TO,["4 AI Tools For","Visual","Brainstorming"],
 ["Get ideas out of your head and on","screen."],
 [T("01","Miro","M","#f0a04b",["Online whiteboard","for teams"],
    ["Collaborative boards for ideas","Offers some AI-assisted features","Good for workshops and planning"]),
  T("02","FigJam","F","#8e7cf0",["Whiteboarding from","Figma"],
    ["Sticky notes, shapes and diagrams","Easy for teams to join in","Offers some AI-assisted features"]),
  T("03","Whimsical","W","#4a90e2",["Simple flowcharts and","mind maps"],
    ["Quick diagrams and mind maps","Clean, easy-to-learn interface","Offers some AI-assisted features"]),
  T("04","Xmind","X","#3bbfad",["Mind mapping","made simple"],
    ["Structure ideas as a branching map","Useful for planning and study","Try the basics before you commit"])],
 ["Which One Will","You Test First?"],["Save this before your next brainstorm —","then send it to someone who","thinks in pictures."],
 "Some ideas only make sense once you can see them. Here are four tools for mapping them out.",
 ["Miro","FigJam","Whimsical","Xmind"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #Brainstorming #MindMapping #AIForBeginners",
 "Bonus tip: Put every idea on the board first without judging it. Group and cut ideas only after you have run out of new ones.")

add("h7b","2026-12-13","18:00","CONCEPT",CO,["What Is","Open-Source AI?"],
 ["AI models shared more openly with","the public."],
 [B("01",["Shared More","Openly"],["Others can download and study it."],
    ["\"Explain open-source AI in simple terms with","one everyday analogy.\""],label=TRY),
  B("02",["Different From","Closed Models"],["Closed models stay with their maker."],
    ["\"Compare an open AI model with a closed one","in a simple table.\""],label=TRY),
  B("03",["Licenses Vary","Widely"],["Open does not always mean unrestricted."],
    ["\"Explain why the license of an AI model","matters before I use it for work.\""],label=TRY),
  B("04",["Trade-Offs","To Weigh"],["Control, cost, and effort."],
    ["\"List 4 pros and cons of using an open model","versus a hosted chatbot.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","follows AI news."],
 "You may have heard the phrase. It matters for who can use, study, and build on AI. Here are the basics.",
 ["Shared more openly","Different from closed models","Licenses vary widely","Trade-offs to weigh"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #OpenSource #AIExplained #AIForBeginners",
 "Bonus tip: Before using any AI model for work, read its license. The word open can still come with limits on how you may use it.")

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
    json.dump(manifest, open("/tmp/claude-0/-home-claude/560c8179-0247-5b52-b768-e42bee0c1cfc/scratchpad/manifest5.json", "w"), indent=1)
