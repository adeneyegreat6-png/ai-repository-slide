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
add("g1a","2026-11-30","08:00","TASK",PA,["Build A Budget","With AI"],
 ["Four prompts to see where your money","goes."],
 [B("01",["List Your","Spending"],["Start with what is real."],
    ["\"Here are my last month's expenses: [paste].","Group them into categories and total","each one.\""]),
  B("02",["Spot The","Leaks"],["Find the small costs that add up."],
    ["\"From this list: [paste]. Which 5 items","could I reduce, and what would that","save per month?\""]),
  B("03",["Set Simple","Limits"],["Give each category a ceiling."],
    ["\"My monthly income is [amount]. Suggest a","simple budget split across these","categories: [list].\""]),
  B("04",["Plan A Monthly","Check-In"],["A budget only works if you revisit it."],
    ["\"Write a 5-question monthly money check-in","I can answer in 10 minutes.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before the month ends —","then send it to someone who wants","a clearer view of their money."],
 "A budget is just a plan for where your money goes. Start with what you already spend.",
 ["List your spending","Spot the leaks","Set simple limits","Plan a monthly check-in"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #Budgeting #PersonalFinance #AIForBeginners",
 "Bonus tip: Share spending totals and categories only. Never paste account numbers, card numbers, or passwords into any AI tool.")

add("g1b","2026-11-30","18:00","CONCEPT",CO,["What Is A","System Prompt?"],
 ["The hidden brief that shapes how an AI","behaves."],
 [B("01",["Instructions Before","You Type"],["Set up behind the scenes."],
    ["\"Explain what a system prompt is in simple","terms with one everyday example.\""],label=TRY),
  B("02",["It Sets The","Role And Tone"],["Formal, friendly, brief, or detailed."],
    ["\"Show how the same question could get two","different answers from two system","prompts.\""],label=TRY),
  B("03",["You Can Do","A Version"],["Start a chat by giving it a role."],
    ["\"For this chat, act as a patient tutor.","Keep answers short and ask me a question","at the end.\""],label=TRY),
  B("04",["It Is Not","Magic"],["The model can still make mistakes."],
    ["\"Why can an AI still get things wrong even","with clear instructions?\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this before your next chat —","then send it to a friend who","uses AI daily."],
 "Before you type a word, an AI may already have been given instructions. Here is how that works.",
 ["Instructions before you type","It sets the role and tone","You can do a version","It is not magic"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #PromptEngineering #AIExplained #AIForBeginners",
 "Bonus tip: Reuse a role you like. Save a short setup line, such as who the AI should act as and how long answers should be, and paste it at the start of each new chat.")

add("g2a","2026-12-01","08:00","TOOL",TO,["4 AI Search","Tools"],
 ["Get answers with sources, not just a","list of links."],
 [T("01","Perplexity","P","#3bbfad",["Answers with","cited sources"],
    ["Answers questions in plain language","Shows the sources it used","Handy for quick research"]),
  T("02","ChatGPT Search","C","#4a90e2",["Searching the web","inside a chat"],
    ["Can look up current information","Lets you follow up in the same chat","Check the sources it points to"]),
  T("03","Google AI Overviews","G","#8e7cf0",["Quick summaries inside","Google Search"],
    ["Adds a short summary to some searches","Links to pages for more detail","Good for fast overviews"]),
  T("04","Microsoft Copilot","M","#f0a04b",["Search help inside","Microsoft tools"],
    ["Answers questions with web results","Fits an existing Microsoft setup","Useful for summarizing pages"])],
 ["Which One Will","You Test First?"],["Save this before your next search —","then send it to someone who","researches a lot."],
 "A search engine gives you links. An AI search tool gives you an answer. Here are four to try.",
 ["Perplexity","ChatGPT Search","Google AI Overviews","Microsoft Copilot"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #AISearch #Research #AIForBeginners",
 "Bonus tip: Always open at least one of the cited sources. If the source does not actually say what the answer claims, trust the source, not the summary.")

add("g2b","2026-12-01","18:00","TASK",PA,["Improve Your","LinkedIn Profile"],
 ["Four prompts to make a stronger first","impression."],
 [B("01",["Write A Clear","Headline"],["Say what you do and for whom."],
    ["\"Here is my role and experience: [paste].","Write 5 LinkedIn headline options under","120 characters.\""]),
  B("02",["Rewrite Your","About Section"],["Sound human, not like a brochure."],
    ["\"Rewrite my About section in a warm, plain","tone. Keep it under 150 words and use","only facts I give: [paste].\""]),
  B("03",["Show Results","In Experience"],["Lead with what you achieved."],
    ["\"Turn these job duties into 3 bullets that","show results. Do not invent numbers:","[paste].\""]),
  B("04",["Choose Your","Skills"],["Match what you want to be found for."],
    ["\"Based on this target role: [role], which","10 skills should I list on my profile?\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before you update your profile —","then send it to someone job","hunting."],
 "People decide in seconds whether to read your profile. Make those seconds count.",
 ["Write a clear headline","Rewrite your About section","Show results in experience","Choose your skills"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #LinkedIn #CareerTips #AIForBeginners",
 "Bonus tip: Read your finished About section out loud. If any sentence sounds like something you would never say, change it so the profile still sounds like you.")

add("g3a","2026-12-02","08:00","TASK",PA,["Give A Confident","Presentation"],
 ["Four prompts to prepare what you say,","not just what you show."],
 [B("01",["Know Your","Audience"],["Decide what they care about."],
    ["\"I am presenting [topic] to [audience].","List 5 things they likely care about","and 3 questions they may ask.\""]),
  B("02",["Build The","Story"],["Give your talk a clear order."],
    ["\"Suggest a simple structure for a 10-minute","talk on [topic]: opening, 3 points,","and a closing line.\""]),
  B("03",["Write Short","Speaker Notes"],["Prompts, not a full script."],
    ["\"Turn this outline into short speaker notes,","max 2 lines per slide: [paste].\""]),
  B("04",["Practice The","Q&A"],["Prepare for tricky questions."],
    ["\"Act as an audience member. Ask me 5","difficult questions about [topic] one at","a time and react to my answers.\""])],
 ["Which One Will","You Use First?"],["Save this before your next talk —","then send it to a colleague who","has to present."],
 "Confidence comes from preparation. Let AI help you prepare the part nobody sees.",
 ["Know your audience","Build the story","Write short speaker notes","Practice the Q&A"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #PublicSpeaking #Presentations #AIForBeginners",
 "Bonus tip: Time yourself reading the speaker notes aloud once. Talks almost always run longer than expected, so cut a point before the day, not during it.")

add("g3b","2026-12-02","18:00","TOOL",TO,["4 AI Tools For","Automating","Tasks"],
 ["Connect your apps and skip the","copy and paste."],
 [T("01","Zapier","Z","#f0a04b",["Connecting apps with","simple automations"],
    ["Links thousands of popular apps","Runs steps when something happens","Beginner friendly to start"]),
  T("02","Make","M","#8e7cf0",["Visual, flowchart","style workflows"],
    ["Build automations on a visual canvas","Handles multi-step workflows","Good if you like seeing the flow"]),
  T("03","Microsoft Power Automate","P","#4a90e2",["Automation inside","Microsoft 365"],
    ["Automates tasks across Microsoft apps","Fits an existing Microsoft setup","Includes ready-made templates"]),
  T("04","IFTTT","I","#3bbfad",["Simple if-this-then-that","rules"],
    ["Connects apps and smart devices","Built around simple triggers","A light way to try automation"])],
 ["Which One Will","You Test First?"],["Save this before your next repeat task —","then send it to someone who","does the same thing daily."],
 "If you do the same task every week, a tool can probably do it for you.",
 ["Zapier","Make","Microsoft Power Automate","IFTTT"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #Automation #Productivity #AIForBeginners",
 "Bonus tip: Write down one task you repeat every week, then list its steps in order. If you can describe the steps clearly, you can almost always automate them.")

add("g4a","2026-12-03","08:00","CONCEPT",CO,["What Is","Chain-Of-Thought","Prompting?"],
 ["Ask the AI to work step by step."],
 [B("01",["Show The","Steps"],["Reasoning laid out in order."],
    ["\"Explain chain-of-thought prompting in simple","terms with one everyday example.\""],label=TRY),
  B("02",["It Helps With","Multi-Step Tasks"],["Maths, plans, and comparisons."],
    ["\"Solve this step by step and explain each","step: [problem].\""],label=TRY),
  B("03",["Easy To","Ask For"],["A few words can change the format."],
    ["\"Think through this step by step before","giving your final answer: [question].\""],label=TRY),
  B("04",["Check Each","Step"],["Wrong steps can lead to wrong answers."],
    ["\"List the steps you used, and mark any","assumptions I should double-check.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this before your next hard question —","then send it to a friend who","uses AI daily."],
 "Sometimes a better answer is just a better way of asking. Here is a simple technique.",
 ["Show the steps","It helps with multi-step tasks","Easy to ask for","Check each step"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #PromptEngineering #AIExplained #AIForBeginners",
 "Bonus tip: If an AI gives a final answer without steps, ask it to show its working afterwards. Reading the steps makes it much easier to spot where it went wrong.")

add("g4b","2026-12-03","18:00","TASK",PA,["Cook Smarter","At Home With AI"],
 ["Four prompts for easier meals and less","waste."],
 [B("01",["Cook With What","You Have"],["Start from your fridge."],
    ["\"I have [ingredients]. Suggest 3 simple","dinners I can make in under 30 minutes.\""]),
  B("02",["Plan A Week","Of Meals"],["Fewer daily decisions."],
    ["\"Plan 5 dinners for [number] people on a","budget of [amount]. Reuse ingredients","across meals.\""]),
  B("03",["Build The","Shopping List"],["Shop once, not three times."],
    ["\"Turn this meal plan into a shopping list","grouped by supermarket aisle: [paste].\""]),
  B("04",["Use Up The","Leftovers"],["Give yesterday's dinner a new life."],
    ["\"I have leftover [food]. Suggest 3 different","ways to turn it into a new meal.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your next shop —","then send it to someone who asks","\"what is for dinner?\" daily."],
 "Dinner is rarely hard to cook. It is hard to decide. Let AI make the first suggestion.",
 ["Cook with what you have","Plan a week of meals","Build the shopping list","Use up the leftovers"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #MealPlanning #HomeCooking #AIForBeginners",
 "Bonus tip: Tell the AI about any allergies or dietary needs in your first prompt, and always check food safety and cooking times against a trusted source.")

add("g5a","2026-12-04","08:00","TOOL",TO,["4 AI Tools For","Image Creation"],
 ["Turn a written idea into a picture."],
 [T("01","Adobe Firefly","A","#f0a04b",["Creating images","from text prompts"],
    ["Generates images from a description","Part of the Adobe ecosystem","Useful for creative drafts"]),
  T("02","Midjourney","M","#8e7cf0",["Stylized, artistic","images"],
    ["Known for distinctive visual styles","Popular with artists and designers","Learning the prompts takes practice"]),
  T("03","Ideogram","I","#4a90e2",["Images that include","text"],
    ["Generates images from prompts","Often used for posters and graphics","Try several versions of one idea"]),
  T("04","Canva","C","#3bbfad",["Design and image","creation in one place"],
    ["Includes AI image and design features","Templates for social posts and slides","Beginner friendly to start"])],
 ["Which One Will","You Test First?"],["Save this before your next design —","then send it to a creator or","a small business owner."],
 "You do not need to draw to create an image. You need to describe what you want.",
 ["Adobe Firefly","Midjourney","Ideogram","Canva"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #AIImages #Design #AIForBeginners",
 "Bonus tip: Describe the subject, the style, and the mood in your prompt. Then change just one of those three at a time so you can see what each one does.")

add("g5b","2026-12-04","18:00","TASK",PA,["Read Long Documents","Faster With AI"],
 ["Four prompts to get the point without","skimming blindly."],
 [B("01",["Get The","Big Picture"],["Understand the point first."],
    ["\"Summarize this document in 5 bullets for","someone seeing it for the first time:","[paste].\""]),
  B("02",["Pull Out The","Key Facts"],["Names, dates, and numbers."],
    ["\"List every date, deadline, and amount","mentioned in this text: [paste].\""]),
  B("03",["Find What","Needs Action"],["Know what you must do."],
    ["\"What actions or decisions does this","document ask of me? List them with any","deadlines.\""]),
  B("04",["Ask About","The Details"],["Go deeper where it matters."],
    ["\"Explain the section about [topic] in plain","language and quote the exact words it","comes from.\""])],
 ["Which One Will","You Use First?"],["Save this before your next long read —","then send it to someone drowning","in documents."],
 "Nobody has time to read everything. Use AI to find what matters, then read that part properly.",
 ["Get the big picture","Pull out the key facts","Find what needs action","Ask about the details"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #Productivity #Summarizing #AIForBeginners",
 "Bonus tip: For contracts, policies, or anything important, use the AI summary only to find the right section, then read that section yourself before you act.")

add("g6a","2026-12-05","08:00","CONCEPT",CO,["What Is","Generative AI?"],
 ["AI that creates new content, not just","sorts it."],
 [B("01",["Creates New","Content"],["Text, images, audio, and more."],
    ["\"Explain generative AI in simple terms with","one everyday example.\""],label=TRY),
  B("02",["Different From","Older AI"],["Older systems mostly sort or predict."],
    ["\"Compare an AI that sorts emails into","folders with one that writes an email.\""],label=TRY),
  B("03",["Learns Patterns","From Data"],["It generates from what it has seen."],
    ["\"Describe in simple terms how a model can","generate a new sentence it never saw.\""],label=TRY),
  B("04",["Useful, But","Not Perfect"],["Review what it produces."],
    ["\"List 4 things I should check in any","AI-generated text before I use it.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who is","curious about AI."],
 "You hear the term everywhere. Here is what generative AI actually means.",
 ["Creates new content","Different from older AI","Learns patterns from data","Useful, but not perfect"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #GenerativeAI #AIExplained #AIForBeginners",
 "Bonus tip: When you use generative AI for something that matters, treat the output as a first draft and add one thing only you know, such as a real example from your own experience.")

add("g6b","2026-12-05","18:00","TASK",PA,["Declutter One Room","With AI"],
 ["Four prompts to make a big job feel","small."],
 [B("01",["Describe The","Mess"],["Start with what is actually there."],
    ["\"My [room] has [list of items and problems].","Suggest a simple order to tackle it.\""]),
  B("02",["Sort Into","Groups"],["Keep, donate, bin, or relocate."],
    ["\"Help me sort these items into keep,","donate, recycle, or move elsewhere:","[list].\""]),
  B("03",["Plan A","One-Hour Reset"],["Short sessions beat marathons."],
    ["\"Create a 60-minute plan to declutter my","[room] with 10-minute steps and breaks.\""]),
  B("04",["Keep It","Tidy"],["Make the new order last."],
    ["\"Suggest 5 small daily habits that keep","a [room] from getting cluttered again.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before the weekend —","then send it to someone with","a room they keep avoiding."],
 "A messy room feels like a big job. Break it into one-hour pieces and it stops being one.",
 ["Describe the mess","Sort into groups","Plan a one-hour reset","Keep it tidy"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #Decluttering #HomeOrganization #AIForBeginners",
 "Bonus tip: Set a timer for the hour and stop when it ends, even if the room is not finished. Stopping on time makes it easier to start again next week.")

add("g7a","2026-12-06","08:00","TOOL",TO,["4 AI Tools For","Learning New","Topics"],
 ["Study smarter with a patient guide."],
 [T("01","Khanmigo","K","#3bbfad",["Guided practice with","an AI tutor"],
    ["Made by Khan Academy for learners","Designed to guide, not just answer","Availability depends on your plan"]),
  T("02","Quizlet","Q","#4a90e2",["Flashcards and","practice quizzes"],
    ["Create study sets from your notes","Offers AI-assisted study features","Good for memorizing key terms"]),
  T("03","Coursera","C","#8e7cf0",["Structured online","courses"],
    ["Courses from universities and companies","Offers AI-assisted learning features","Good when you want a clear path"]),
  T("04","ChatGPT","C","#f0a04b",["Explaining topics at","your level"],
    ["Ask it to explain in simpler terms","Can quiz you on what you learned","Check facts with a trusted source"])],
 ["Which One Will","You Test First?"],["Save this before you start learning —","then send it to a student or a","career changer."],
 "The best tool to learn with is the one you will actually open tomorrow.",
 ["Khanmigo","Quizlet","Coursera","ChatGPT"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #LearningOnline #Education #AIForBeginners",
 "Bonus tip: After you learn something, close the tool and explain it out loud in your own words. If you get stuck, that is exactly the part to review.")

add("g7b","2026-12-06","18:00","CONCEPT",CO,["What Is A","Neural Network?"],
 ["The idea behind much of modern AI."],
 [B("01",["Layers Of","Simple Units"],["Many small parts working together."],
    ["\"Explain a neural network in simple terms","with one everyday analogy.\""],label=TRY),
  B("02",["Inputs Become","Outputs"],["Data goes in, a result comes out."],
    ["\"Walk me through how a neural network might","recognize a handwritten number.\""],label=TRY),
  B("03",["Connections Get","Adjusted"],["Training tunes how strong each link is."],
    ["\"Explain in plain language what it means","to adjust the weights of a network.\""],label=TRY),
  B("04",["Powerful, But","Hard To Explain"],["Why it works can be unclear."],
    ["\"Why is it often hard to explain exactly why","a neural network gave a certain answer?\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","wants the basics."],
 "The term sounds complicated. The core idea is simpler than most people think.",
 ["Layers of simple units","Inputs become outputs","Connections get adjusted","Powerful, but hard to explain"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #NeuralNetworks #AIExplained #AIForBeginners",
 "Bonus tip: If an explanation uses jargon, ask the AI to retell it using an analogy from something you already know, such as cooking, sport, or travel.")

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
    json.dump(manifest, open("/tmp/claude-0/manifest4.json", "w"), indent=1)
