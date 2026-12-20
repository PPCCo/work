# Business Plan Query
I have built an AI-based (Claude/Agentic) publishing framework for publishing all kinds of digital/printable products, including different types of books, like Kids Reading Books, Illustrations books, Storybooks, games collections like sudoku, Non-fiction Informative books for kids and teens. It also generates the relevant images using `draw-things-cli` or by generating a prompt that I can give to an external tool like Dall-E or Midjourney.

It's a complete publishing system that does market research, content ideation and development and audit, audience and seo strategy, marketing, SEO and discovery on ideas, trends, concepts, etc. There is a lot more that the framework does.

As you can imagine, my framework is an enterprise grade sophisticated publishing framework that translates technical AI capability into speed, volume, and niche hyper-targeting. For end consumers, it solves their need for highly specific, high-quality emotional escapes (education, information, fun, time-spend).

And while my workflow already works for different types of books, I want the prompt to instruct my ClaudeCode to enhance the framework by adding a new category of books called trivia books, also known as fun fact books. These will be Fact + trivia style books. That's because there are lots of hidden opportunities to make books in this niche, and they are very popular right now and there is a growing trend of people trying to find ways to stop scrolling mindlessly on phones, and trivia books are a great way to help stop that. And there are two types of trivia books I want to focus on. One is kids books. So for example, a book aimed at boys who enjoy gross facts. Each chapter can be themed around something that people consider gross, for example ears or nose. The trivia book will have multiple choice questions, and the end of the chapter, it will contain the answers in the form of a list of fun facts. So, it's a simple little book that is perfect for kids mixing and matching text with images.

The other type of book in the same Fact + trivia style category will be aimed at adults, a really simple trivia book with fun facts aimed to be read during downtime, like when you're on the toilet or waiting in the car for something. This is exactly the sort of time when people usually pick up their phones and scroll, which is why these books have become so popular. They help people not do that and instead stay off of their screens. A really simple book, for example featuring little boxes with fun trivia facts about specific topics like animals paired with pictures.

## TASK

I want you to do some research on things like which types of trivia books have potential, what people are generally looking for (demand), easy entry, profitability etc.

After doing the above research, I want you to write a prompt that would instruct my ClaudeCode to update and enhance my framework to create trivia books. Create any trivia related files, for example, skills, rules, standards, patterns, guardrails, industry best practices, etc that are generic in nature and can be directly copied as-is. More specific instructions like workflows, scripts, development paradigms, etc should go into the prompt because my ClaudeCode will have a better understanding to align your prompt instructions and files to the rest of my existing framework.

## IMPORTANT

- The above are just random ideas. I'm expecting you to act like a Claude expert and a Prompt Engineer, and come up with the best ideas and instructions and put them into the prompt that I can give to my ClaudeCode to enhance my framework for trivia books. If I have missed anything, you add it to the prompt.
- create any generic trivia related files, for example, skills, standards,  etc that could be used by my Claude. More specific instructions like workflows or patterns should go into the prompt because my ClaudeCode will have a better understanding to align your prompt instructions and files to the rest of my existing framework.
- I'll be using Opus 5.5, but WebSearch tools is not available in my ClaudeCode, so do generate files or the content which might require WebSearch to ensure latest data is used for implementation.
- Create a downloadable zip of all the files you generate including the prompt that I should give to my Claude.

---

## RESPONSE

I'll start by researching the trivia/fun-fact book market (demand, competition, profitability, KDP rules), then build the generic framework files and the Claude Code prompt, and zip it all.

Research is done. I'm now writing the pack's files: market report, eight skills, rules, standards, templates and the Claude Code prompt.

Skills are written. Next up are the rules, standards and templates.

Your pack is ready as `trivia-books-pack.zip`: a prompt for Claude Code, a market research report, and 21 drop-in files for your `.claude/` folder. I checked that every file reference resolves and that all eight skills have valid headers.

**What I found**
- **Demand:** Demand looks real and long-lived. Franchises like Uncle John's Bathroom Reader, Nat Geo's *Weird But True! Gross*, DK's *1,000 Amazing Gross Facts* and the per-age "Gross Facts Every N Year Old Needs to Know" series have sold for years.
- **Positioning:** Print-preference and digital-detox articles support your "stop scrolling" angle. That is a marketing hook, not proof that trivia books specifically are surging.
- **Your edge:** Kids gross-fact books are mostly passive reading, so your quiz-then-reveal format stands out. For adults, the gap is the small fact boxes with a picture on each.
- **Profit:** Use a black-and-white interior with a full-colour cover, 100–140 pages, at US$9.99 or more. KDP pays 60% royalty at US$9.99+ and 50% below that. A 120-page premium-colour book at US$14.99 earns about US$0.19 per copy, while black-and-white at US$9.99 earns about US$3.55.

**Things I added that you didn't mention**
- **Fact checking:** The biggest risk is wrong facts. Claude Code has no web access, so the pack builds a fact ledger with evidence tiers. A book can't be marked ready until the facts are verified. The verification itself is done by you in a web-enabled Claude chat, using a prompt I supplied.
- **KDP AI disclosure:** KDP requires you to disclose AI-written text and AI-generated images, even if you edit them afterwards. Your books fall into that, so the pack records honest answers per book.
- **Trademark screening and safe-content rules:** These cover titles and mascots, and keep "gross" humour age-appropriate for kids.
- **A reusable fact bank:** It feeds spin-offs such as Etsy printables, flash cards and social posts, and corrections carry across every book that used a fact.
- **A pilot-first rollout:** Claude Code builds two small sample books first, before any full book.

**Limits you should know**
- I couldn't see Amazon sales ranks or keyword data, so there are no measured sales figures. The report ends with a 30-minute manual check to run per niche.
- Two income anecdotes I found online (about US$400 a month for a quiz book, and about US$3,600 estimated sales for a seniors title) are unverified, so don't plan around them.
- Print costs and royalty rates are as of today, so confirm them in KDP's calculator before pricing.

**To use it:** copy the folder into your framework repo as `trivia-pack/`, then paste `PROMPT-FOR-CLAUDE-CODE.md` into Claude Code. It pauses after writing its integration plan so you can approve before it changes anything.

I'd start with the kids gross-facts quiz book (ages 7–10) and the adult animal fun-facts book.

Files are in the zip:
- trivia-books-pack.zip
