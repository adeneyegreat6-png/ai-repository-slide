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
add("i1a","2026-12-14","08:00","TASK",PA,["Prepare For A Job","Interview With AI"],
 ["Four prompts to walk in ready."],
 [B("01",["Study The","Role"],["Know what they will look for."],
    ["\"Here is a job post: [paste]. List the 5","questions an interviewer is likely to ask.\""]),
  B("02",["Build Your","Stories"],["Prepare real examples."],
    ["\"Help me turn this experience into a short","story: situation, action, result: [paste].\""]),
  B("03",["Practice Out","Loud"],["Get questions one at a time."],
    ["\"Act as an interviewer for [role]. Ask me","one question at a time and wait.\""]),
  B("04",["Ask Smart","Questions"],["Show you have thought it through."],
    ["\"Suggest 5 thoughtful questions I could ask","at the end of an interview for [role].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your interview —","then send it to someone job","hunting."],
 "An interview is easier when you have already said your answers out loud. Here is how AI can help you practise.",
 ["Study the role","Build your stories","Practice out loud","Ask smart questions"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #JobInterview #CareerTips #AIForBeginners",
 "Bonus tip: After each practice answer, ask the AI what was unclear, then repeat the answer aloud in your own words. Speaking it is what builds confidence.")

add("i1b","2026-12-14","18:00","TOOL",TO,["4 AI Tools For","Email"],
 ["Draft, sort and reply with less","effort."],
 [T("01","Gmail","G","#f0a04b",["Email for Google","account users"],
    ["Offers some AI-assisted writing features","Works in the browser and on phones","Features can depend on your plan"]),
  T("02","Outlook","O","#4a90e2",["Email in the Microsoft","ecosystem"],
    ["Offers some AI-assisted features","Fits an existing Microsoft setup","Features can depend on your plan"]),
  T("03","Superhuman","S","#8e7cf0",["A fast inbox for","heavy email users"],
    ["Built around speed and keyboard use","Offers some AI-assisted features","Check the plans before you commit"]),
  T("04","Spark","S","#3bbfad",["Shared inboxes for","small teams"],
    ["Lets teams work on email together","Offers some AI-assisted features","Try the basics before you commit"])],
 ["Which One Will","You Test First?"],["Save this before your inbox fills —","then send it to someone who","lives in email."],
 "Email takes more time than most of us admit. Here are four tools that can lighten the load.",
 ["Gmail","Outlook","Superhuman","Spark"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #Email #Productivity #AIForBeginners",
 "Bonus tip: Read every AI-drafted email aloud before you send it. If it does not sound like you, change the first and last lines first.")

add("i2a","2026-12-15","08:00","CONCEPT",CO,["What Is An AI","Hallucination?"],
 ["When AI states something that is not","true."],
 [B("01",["A Confident","Wrong Answer"],["It can sound sure and still be wrong."],
    ["\"Explain what an AI hallucination is in","simple terms with one everyday example.\""],label=TRY),
  B("02",["Why It","Happens"],["It predicts, it does not look up."],
    ["\"Explain in simple terms why a language","model can make up facts.\""],label=TRY),
  B("03",["Where To","Be Careful"],["Names, numbers and sources."],
    ["\"List the kinds of details an AI is most","likely to get wrong and why.\""],label=TRY),
  B("04",["How To","Check"],["Verify before you rely on it."],
    ["\"Give me a simple routine to fact-check an","answer I got from an AI chatbot.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","uses chatbots."],
 "AI can sound sure and still be wrong. Here is what a hallucination is and how to catch one.",
 ["A confident wrong answer","Why it happens","Where to be careful","How to check"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #AIHallucination #AIExplained #AIForBeginners",
 "Bonus tip: Ask the AI to say when it is unsure, and treat any specific name, date or number as something to confirm from a trusted source.")

add("i2b","2026-12-15","18:00","TASK",PA,["Prepare To","Negotiate"],
 ["Four prompts for a calmer, clearer","conversation."],
 [B("01",["Know Your","Goal"],["Decide what a good result is."],
    ["\"I want to negotiate [topic]. Ask me 5","questions to clarify my goals and limits.\""]),
  B("02",["Build Your","Case"],["Back your ask with reasons."],
    ["\"Help me list 3 reasons that support my","request, using only facts I give: [paste].\""]),
  B("03",["Expect The","Pushback"],["Plan for their side."],
    ["\"List the objections the other side might","raise and a calm reply to each.\""]),
  B("04",["Rehearse","It"],["Practice the real conversation."],
    ["\"Play the other side of this negotiation.","Respond to me one message at a time.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your next talk —","then send it to someone about","to ask for more."],
 "Most negotiations are won in the preparation. Here is how AI can help you get ready.",
 ["Know your goal","Build your case","Expect the pushback","Rehearse it"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #Negotiation #CareerTips #AIForBeginners",
 "Bonus tip: Decide your walk-away point before the conversation starts and write it down yourself. The AI cannot know what you are really willing to accept.")

add("i3a","2026-12-16","08:00","TASK",PA,["Write Your Short","Bio With AI"],
 ["Four prompts for a bio you are proud","of."],
 [B("01",["List Your","Facts"],["Start with what is true."],
    ["\"Here are my role, skills and achievements:","[paste]. Organize them into key points.\""]),
  B("02",["Pick Your","Audience"],["A bio for who is reading."],
    ["\"Who is this bio for: clients, employers or","a conference? Ask me 3 questions.\""]),
  B("03",["Draft Three","Lengths"],["One line, one paragraph, more."],
    ["\"Write my bio in 20, 50 and 100 words in","the third person, using only my facts.\""]),
  B("04",["Make It","Sound Like You"],["Keep your own voice."],
    ["\"Rewrite this bio to sound warm and plain,","without buzzwords or big claims: [paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your next profile —","then send it to someone who","hates writing about themselves."],
 "Writing about yourself is hard. Give AI the facts and let it help with the words.",
 ["List your facts","Pick your audience","Draft three lengths","Make it sound like you"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #PersonalBrand #Writing #AIForBeginners",
 "Bonus tip: Read the finished bio aloud and delete any sentence you would never say in conversation. A bio should sound like a person, not a brochure.")

add("i3b","2026-12-16","18:00","TOOL",TO,["4 AI Tools For","Video Editing"],
 ["Cut, caption and polish clips faster."],
 [T("01","CapCut","C","#3bbfad",["Quick edits for","short videos"],
    ["Popular for short-form video","Offers some AI-assisted features","Works on phones and computers"]),
  T("02","Descript","D","#8e7cf0",["Editing video by","editing text"],
    ["Edit a transcript to edit the video","Offers some AI-assisted features","Check the plans before you commit"]),
  T("03","Runway","R","#f0a04b",["AI-powered video","creation and editing"],
    ["Focused on AI video features","Useful for creative experiments","Try the free options first"]),
  T("04","Canva","C","#4a90e2",["Simple video for","non-designers"],
    ["Templates make a start easy","Offers some AI-assisted features","Features can depend on your plan"])],
 ["Which One Will","You Test First?"],["Save this before your next video —","then send it to someone who","creates content."],
 "Video editing can feel like a second job. Here are four tools that can speed it up.",
 ["CapCut","Descript","Runway","Canva"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #VideoEditing #ContentCreation #AIForBeginners",
 "Bonus tip: Watch your finished video once with the sound off. If the captions and visuals still make sense, your message will reach people scrolling quietly.")

add("i4a","2026-12-17","08:00","CONCEPT",CO,["What Is An","AI Token?"],
 ["The small pieces AI reads and writes."],
 [B("01",["Text Is Split","Into Pieces"],["Words become smaller parts."],
    ["\"Explain what a token is in an AI language","model, in simple terms with an example.\""],label=TRY),
  B("02",["Tokens Are","Not Words"],["One word can be several tokens."],
    ["\"Explain why a token is not the same as a","word, using a long word as an example.\""],label=TRY),
  B("03",["Length Has","Limits"],["Prompt and reply both count."],
    ["\"Explain why prompts and replies are limited","by tokens, in simple terms.\""],label=TRY),
  B("04",["Why It","Matters"],["Cost and length can depend on them."],
    ["\"Explain why some AI services measure usage","in tokens. Keep it simple.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","wants the basics."],
 "You may have seen the word in AI settings. Here is what a token is, in plain language.",
 ["Text is split into pieces","Tokens are not words","Length has limits","Why it matters"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #Tokens #AIExplained #AIForBeginners",
 "Bonus tip: If an AI tool cuts off an answer or forgets an earlier part of a long chat, try a shorter prompt or start a fresh conversation with a brief summary.")

add("i4b","2026-12-17","18:00","TASK",PA,["Learn A New Skill","In 30 Days"],
 ["Four prompts to turn a wish into a","plan."],
 [B("01",["Define","The Skill"],["Be clear about what done means."],
    ["\"I want to learn [skill]. Ask me 5 questions","to define a realistic 30-day goal.\""]),
  B("02",["Break It","Down"],["Small parts, one at a time."],
    ["\"Break [skill] into the 6 smaller skills I","should learn first, in order.\""]),
  B("03",["Build A","Daily Plan"],["Short sessions you can keep."],
    ["\"Create a 30-day plan with [20] minutes a","day and one small project each week.\""]),
  B("04",["Test","Yourself"],["Check what has stuck."],
    ["\"Quiz me on what I have learned about","[skill] so far, one question at a time.\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before you start —","then send it to someone with a new","year goal."],
 "Learning something new feels big until you break it down. Here is how AI can help you start.",
 ["Define the skill","Break it down","Build a daily plan","Test yourself"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #LearningNewSkills #SelfImprovement #AIForBeginners",
 "Bonus tip: Practise the skill itself every day, even for a few minutes. Reading about it with AI helps, but doing it is what makes it stick.")

add("i5a","2026-12-18","08:00","TOOL",TO,["4 AI Tools For","Graphic Design"],
 ["Make clean visuals without a design","degree."],
 [T("01","Canva","C","#3bbfad",["Easy designs from","templates"],
    ["Templates for posts, slides and more","Offers some AI-assisted features","Features can depend on your plan"]),
  T("02","Adobe Express","A","#f0a04b",["Quick content from","Adobe"],
    ["Simple tools for social and print","Offers some AI-assisted features","Features can depend on your plan"]),
  T("03","Figma","F","#8e7cf0",["Collaborative design","for teams"],
    ["Used for interface and product design","Offers some AI-assisted features","Has a learning curve for beginners"]),
  T("04","Microsoft Designer","M","#4a90e2",["Designs inside the","Microsoft ecosystem"],
    ["Create graphics from a text description","Fits an existing Microsoft setup","Features can depend on your plan"])],
 ["Which One Will","You Test First?"],["Save this before your next post —","then send it to someone who needs","good-looking visuals."],
 "You do not need to be a designer to make something clear and clean. Here are four tools to try.",
 ["Canva","Adobe Express","Figma","Microsoft Designer"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #GraphicDesign #Creativity #AIForBeginners",
 "Bonus tip: Limit yourself to two fonts and three colours. A simple, consistent look usually reads better than a clever one.")

add("i5b","2026-12-18","18:00","TASK",PA,["Write A Clear","Work Report"],
 ["Four prompts for reports people finish","reading."],
 [B("01",["Know The","Reader"],["Who needs what from this?"],
    ["\"My report is for [reader]. Ask me 4","questions about what they need to decide.\""]),
  B("02",["Organize","Your Notes"],["Turn a pile into a structure."],
    ["\"Here are my notes: [paste]. Group them","under 4 clear headings.\""]),
  B("03",["Write The","Summary"],["Lead with what matters."],
    ["\"Write a 3-sentence summary of this report","for a busy reader: [paste].\""]),
  B("04",["Edit For","Clarity"],["Cut jargon and filler."],
    ["\"Rewrite this section in plain language and","shorter sentences. Keep every fact: [paste].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before your next report —","then send it to a colleague who","writes a lot."],
 "A good report saves the reader time. Here is how to write one without staring at a blank page.",
 ["Know the reader","Organize your notes","Write the summary","Edit for clarity"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #WorkplaceSkills #Writing #AIForBeginners",
 "Bonus tip: Check every figure and name in the final report against your original source. AI can restructure your words, but it can also slip when handling numbers.")

add("i6a","2026-12-19","08:00","CONCEPT",CO,["What Is A","Context Window?"],
 ["How much an AI can keep in mind at","once."],
 [B("01",["The AI's","Working Memory"],["What it can see in one chat."],
    ["\"Explain what a context window is in simple","terms with an everyday analogy.\""],label=TRY),
  B("02",["It Has A","Limit"],["Too much and old parts drop out."],
    ["\"Explain what can happen when a chat gets","longer than the context window.\""],label=TRY),
  B("03",["Not The Same","As Memory"],["It is not long-term learning."],
    ["\"Explain the difference between a context","window and an AI remembering me.\""],label=TRY),
  B("04",["Use It","Well"],["Put key facts up front."],
    ["\"Give me 3 tips for getting better answers","in a long AI chat. Keep it simple.\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","chats with AI daily."],
 "Ever had an AI forget what you said earlier? This idea is often the reason.",
 ["The AI's working memory","It has a limit","Not the same as memory","Use it well"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #ContextWindow #AIExplained #AIForBeginners",
 "Bonus tip: In a long chat, restate your goal and the key facts in one short message before asking a new question. It keeps the important details close.")

add("i6b","2026-12-19","18:00","TASK",PA,["Find The Right","Gift With AI"],
 ["Four prompts for thoughtful gifts."],
 [B("01",["Describe","The Person"],["Interests, not stereotypes."],
    ["\"I am buying a gift for [person]. They like","[interests]. Ask me 5 more questions.\""]),
  B("02",["Set Your","Limits"],["Budget, time and delivery."],
    ["\"My budget is [amount] and I need it by","[date]. Suggest 10 ideas that fit.\""]),
  B("03",["Think Beyond","Things"],["Experiences and small gestures."],
    ["\"Suggest 5 gift ideas that are experiences","or handmade, for [person].\""]),
  B("04",["Write The","Card"],["A few warm, honest words."],
    ["\"Write a short, warm card message for","[person] in a [simple] tone: [details].\""])],
 ["Which Prompt Is","Your Favorite?"],["Save this before you shop —","then send it to someone who leaves","gifts to the last minute."],
 "The best gifts show you paid attention. Here is how AI can help you find one.",
 ["Describe the person","Set your limits","Think beyond things","Write the card"],
 "Which one will you try first? Comment the number 👇",
 "#LearnAIWithDoyin #PracticalAI #GiftIdeas #Holidays #AIForBeginners",
 "Bonus tip: Check prices, stock and delivery dates on the shop's own website. AI can suggest ideas, but it cannot see what is available today.")

add("i7a","2026-12-20","08:00","TOOL",TO,["4 AI Tools For","Spreadsheets"],
 ["Get formulas and summaries without","the headache."],
 [T("01","Microsoft Excel","E","#3bbfad",["The classic spreadsheet","tool"],
    ["Widely used in work and study","Offers some AI-assisted features","Features can depend on your plan"]),
  T("02","Google Sheets","G","#4a90e2",["Spreadsheets in the","browser"],
    ["Easy to share and edit together","Offers some AI-assisted features","Features can depend on your plan"]),
  T("03","Airtable","A","#f0a04b",["Spreadsheet-style","databases"],
    ["Mixes tables with views and forms","Offers some AI-assisted features","Check the plans before you commit"]),
  T("04","Rows","R","#8e7cf0",["A modern take on","the spreadsheet"],
    ["A spreadsheet with built-in integrations","Offers some AI-assisted features","Try the basics before you commit"])],
 ["Which One Will","You Test First?"],["Save this before your next sheet —","then send it to someone who","fears formulas."],
 "Spreadsheets do not have to be scary. Here are four tools that can make them friendlier.",
 ["Microsoft Excel","Google Sheets","Airtable","Rows"],
 "Which one will you test? Comment the number 👇",
 "#LearnAIWithDoyin #AITools #Spreadsheets #Productivity #AIForBeginners",
 "Bonus tip: When an AI suggests a formula, test it on three rows where you already know the answer before you trust it on the whole sheet.")

add("i7b","2026-12-20","18:00","CONCEPT",CO,["What Is Retrieval","Augmented","Generation?"],
 ["Letting AI look things up before it","answers."],
 [B("01",["Look Up","First"],["Find relevant information, then answer."],
    ["\"Explain retrieval-augmented generation in","simple terms with one everyday analogy.\""],label=TRY),
  B("02",["Using Your","Own Sources"],["Documents, notes and websites."],
    ["\"Explain how an AI can answer questions","using my own documents, in simple terms.\""],label=TRY),
  B("03",["Fewer Made-","Up Answers"],["Grounded in real text."],
    ["\"Explain how looking things up can reduce","wrong answers, and where it can still fail.\""],label=TRY),
  B("04",["Still Worth","Checking"],["Quality depends on the sources."],
    ["\"Why should I still check an answer that","came from retrieved sources?\""],label=TRY)],
 ["Which Idea Was","New To You?"],["Save this the next time someone asks —","then send it to a friend who","follows AI news."],
 "You may see it shortened to RAG. It is a simple idea behind many AI tools that use your documents.",
 ["Look up first","Using your own sources","Fewer made-up answers","Still worth checking"],
 "Which idea was new to you? Comment the number 👇",
 "#LearnAIWithDoyin #AIConcepts #RAG #AIExplained #AIForBeginners",
 "Bonus tip: When a tool answers from your documents, open the source it points to and read the passage yourself before you quote it.")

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
    json.dump(manifest, open("/tmp/claude-0/-home-claude/91d596f3-7519-5d08-96f3-93dd99b9eeed/scratchpad/manifest6.json", "w"), indent=1)
