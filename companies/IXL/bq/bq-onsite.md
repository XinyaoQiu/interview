# IXL Onsite — Behavioral & Conversation Prep

Short sentences. Pause between them.

---

# Part 1 — Answering Questions

## A. Opening

### Q: How are you doing today?

I'm doing great, thanks! A little excited, honestly. How about you?

### Q: Can you briefly introduce yourself?

Sure! So I'm Alex. I did my bachelor's in computer science at Michigan, and my master's at UIUC.
I'm a backend engineer. Most recently I was at NewsBreak, working on the feed and API side. I migrated over 30 APIs to protobuf without breaking anything for users, and I worked on the premium subscription system.
Before that, I interned at TikTok and Tesla, also on backend systems.
Outside of work, I volunteer as a software engineer at JerseySTEM. It's a nonprofit that runs free after-school STEM classes for middle school girls in New Jersey.
That's a big part of why I'm excited about IXL. I really care about education, and I want to build things that help students learn.

---

## A2. Background (only if asked)

### Q: Why did you leave NewsBreak?

I was part of a layoff. The company did a reduction in force, and my position was affected.
It was unexpected, but honestly, it gave me a chance to think about what I really want to work on.
And that's education. So I've been focusing my search on edtech since then.

<!-- ### Q: What have you been doing since July?

A few things.
I've been volunteering at JerseySTEM, building automation for their volunteer program.
I've also been contributing to an open-source project, an AI stock analysis tool with over 60,000 stars on GitHub.
And I've been focusing my job search on education companies, which is how I found IXL. -->

<!-- ### Q: You're applying as a new grad, but you have work experience?

Yeah. I finished my master's at UIUC in December 2025, and joined NewsBreak right after, in February.
So I'm still early in my career. But I've already shipped things in production at scale, and I think that helps me ramp up faster. -->

### Q: Tell me about your open-source work.

The project sends daily stock analysis reports to people through different channels.
I built the Slack channel for it. Simple messages go through a webhook, and charts go through Slack's file upload API with a bot token.
Slack can't display tables well, so I render those reports as images.
I also added retries for rate limits, unit tests, and setup docs in both English and Chinese.
What I liked was that real users started using it right away, and I got feedback directly from them on GitHub.

### Q: Tell me about your Tesla internship.

I built an internal tool for vehicle engineers to plan their tasks, kind of like a Gantt chart. It was Java with Spring Boot on the backend, and React on the frontend.

A lot of engineers started using it pretty quickly, so speed became a big deal. I added Redis caching and database replicas, and it got a lot faster.

I also moved some of the slower work to run in the background with Kafka, so the system stayed stable even when everyone was using it at once.

What I learned is that people only stick with a tool if it's fast and reliable.

### Q: Tell me about your TikTok internship.

I worked on hotel booking, and I had two main projects.

The first one was a big data cleanup. We had billions of old hotel prices that never got deleted, and it was slowing everything down.
So I built a service to clean them up in small batches, and made sure the downstream team's database got cleaned up too.
After that, the timeouts pretty much went away.

The second one was a booking feature. Under hotel videos, there's a banner. Before, tapping it took you to another app.
I built a booking page right inside TikTok, so users could book without leaving.

I learned that a small change, like removing one extra step for the user, can matter as much as a big backend project.

### Q: Tell me about your JerseySTEM work.

I'm on the volunteer tech team. Right now I'm working on connecting our Discord to Salesforce.
Our program instructors join our Discord server, but their contact records live in Salesforce, and the two weren't linked.
So I'm building a small flow. An instructor logs in with Discord, confirms their email, and we find their Salesforce contact and save their Discord name there through Workato.
It's still a proof of concept, but once it's done, the team can see each instructor's Discord info right in Salesforce.

<!-- ### Q: What was challenging about it?

Workato was new to me, so I had to learn it pretty fast.
And since it writes to real data, I spent a lot of time on error handling, like what happens if we can't find the person, or Salesforce is down. -->

### Q: Tell me about your TA experience.

As a senior, I was a TA for the junior database course. I ran weekly office hours and a discussion section, helped students debug SQL queries, and graded the schema design assignments.

The most common issue was that students jumped straight into writing queries without thinking about the data model. So I started drawing ER diagrams on the whiteboard first, and then we turned them into tables together. Normalization was the hardest topic. I used one messy spreadsheet as a running example and fixed it one step at a time, which seemed to make it click for many students.

I also learned to ask "what do you expect this query to return?" instead of giving the answer. Explaining joins and indexes to others also made my own understanding much deeper.

<!-- ### Q: Where are you located?

I'm in Mountain View, so San Mateo is a pretty easy commute. I'm happy to be in the office. -->

---

## B. Motivation

### Q: Why IXL?

First, I really connect with IXL's mission, improving learning for all, because I think education is one of the few areas where good software can change someone's life over the long term. That's also why I volunteer at JerseySTEM. And even there, I've seen how small tech changes can make a real difference.

Second, I spent time on the IXL website. What stood out was how it adapts to the learner. SmartScore doesn't just count correct answers; it pushes you harder as you improve, and when I got a question wrong, the explanation walked me through the reasoning instead of just showing the answer. That's a hard product to build well, because the content, the adaptive logic, and the engineering all have to work together.

Third, the company. IXL has grown steadily for over twenty-five years, and it keeps expanding. It feels like a place that builds things to last. And at a company this size, a new engineer can own real features and see the impact. I want to grow as an engineer somewhere like that.

### Q: Why edtech? Why not a big tech company?

(Also works for: "Is there anything personal that draws you to education?")

There are two reasons.

The main one is that I want to see real impact on students.
At NewsBreak, I worked on news feeds. The engineering was really interesting, with high traffic and lots of APIs.
But it was hard to say how my work actually made someone's life better.
In education, it's really clear. If a kid finally understands fractions, that's a real win.

The other reason is personal. I've seen learning from both sides.

As a student, I grew up in China, and went to school there all the way through high school. In my class, everyone did the same worksheets at the same pace. If you were ahead, you were bored. If you were behind, you just fell further behind.

Then at Michigan, I was a TA for the database course, and I saw the same thing from the other side. Some students got it right away, and others were stuck on the data model for weeks. In office hours, I could only help one student at a time.

So when I tried IXL, the adaptive part really clicked for me. It does what I couldn't do as a TA: give every student practice at their own level.

### Q: What are you looking for when you join a new company?

Three things. First, a mission I care about, so the work feels meaningful beyond the code. Second, a strong engineering culture where I can learn from experienced engineers through code reviews and mentorship, and grow quickly as a new grad. Third, ownership. I want to work on features end to end, from understanding the user's problem to shipping and measuring the result.

IXL fits all three: an education mission, an engineering team that takes pride in robust and elegant code, and a size where new engineers get real responsibility.

### Q: Why are you passionate about computer engineering?

What I love about software is that you can turn an idea into something people actually use, and do it quickly. My first real program was a small tool that generated practice quizzes for my classmates. It was simple, but seeing people use something I built was a feeling I wanted to keep chasing.

I also enjoy the problem solving itself. Debugging an issue or designing a system feels like a puzzle where there's always a cleaner solution if you think a little harder. And software scales: one good solution can help millions of people at once, which is exactly what makes edtech exciting to me.

### Q: If you weren't a software engineer, what would you be?

I'd be a teacher. As a TA at Michigan, the best moments were when a student who'd been stuck suddenly understood a concept. I realized good teaching is about meeting each student where they are.

That's actually one of the reasons IXL appeals to me. A teacher can only personalize for so many students at once, but a product like IXL can give every student practice at the right level with immediate feedback. Working here feels like a way to combine both of the things I care about.

<!-- ### Q: How is education in China different from the U.S.?

I'd say both have strengths.
In China, there's a lot of practice, so your basics get really strong, especially in math.
In the U.S., there's more focus on understanding why, and more flexibility.
I think the best approach combines both: lots of practice, but at the right level, with good explanations.
And honestly, that's pretty much what IXL does. -->

---

## C. Using IXL

### Q: Have you used IXL? What do you think?

Yes! I spent most of my time on the website, since I figured that's how most students actually use IXL, on school Chromebooks in the browser. I tried the app a little too.

The first thing that surprised me was how detailed the skills are. I went to sixth grade math, and fractions isn't just one topic. It's broken into lots of small skills, like comparing fractions, mixed numbers, adding with unlike denominators. If a kid is stuck, you can find exactly where.
And when you hover over a skill, you see a sample question right away. So you know what you're getting into before you click.

Then I practiced a few skills. I like how clean the page is. Just the question, and on the side, your SmartScore, how many questions you've answered, and the time.
SmartScore went up fast at the start. But once I got past 90, into the Challenge Zone, one wrong answer dropped it quite a bit. At first I was a little annoyed! But then I got it. It's measuring real mastery, not just counting right answers.

When I got one wrong on purpose, the explanation was really good. It didn't just show the answer. It went through the steps, and then I clicked "Got it" and kept going.
I also liked the "Learn with an example" button. When you're stuck, it's nice to see one solved first.

### Q: What did you think of the Diagnostic?

What I found clever was that it adapts. If you get one right, the next one is harder. So it finds your level quickly, without a long test.
I also read that it shows a range at first, then narrows it down to one number as it gets more data. I thought that was a smart way to be honest about uncertainty.
And then it builds an action plan of skills to work on. So it connects testing directly to practice.

### Q: What would you improve?

Two small things, and I'm sure the team has thought about both.

First, since there are so many skills, the list for one grade is really long. As a parent, I think I'd feel a bit lost about where to start. Recommendations and the Diagnostic help with that. Maybe that starting point could be even more visible for new families.

Second, when I got a question wrong at a high score, the drop felt a little discouraging. For an adult it's fine, but I can imagine a ten-year-old getting frustrated. I actually read a teacher review that said some students find SmartScore frustrating. Maybe a short encouraging message right after a drop could help.

But you must have a lot of data on this. How does the team usually decide on things like that?

### Q: Overall, what do you think of IXL?

Overall, IXL feels really thoughtful.
The skills are super specific, the feedback is right there when you make a mistake, and SmartScore makes you earn mastery.
And for teachers, standards alignment and analytics make it practical to actually use in class.
It doesn't feel flashy. It feels like it's built by people who really understand teaching.

---

## D. Education & Edtech Views

### Q: What makes good edtech?

I think it comes down to three things.
First, meet the student at the right level. Not too easy, not too hard.
Second, give feedback right away, while the mistake is still fresh.
And third, give the teacher a clear picture, so they know who needs help.
Honestly, I think IXL does all three. That's what got me interested.

### Q: What tech trends have you been following recently? / What do you think about AI in education?

Mostly AI, especially how large language models are changing both software development and education.

On the development side, AI coding assistants are making engineers faster at routine work. But they also make code review, testing, and good judgment more important, because generated code still has to be correct and maintainable.

On the education side, I'm excited, but also a bit careful.
AI tutors can explain concepts in many different ways and respond to each student. But I think accuracy and pedagogy matter more than novelty: an AI tutor that confidently gives wrong answers can hurt learning.
I also read about a two-year study on Khanmigo recently. Almost every student tried it, but most students didn't really keep using it. The researchers said the real bottleneck was engagement, not the AI.
So to me, the hard problem isn't building a chatbot. It's getting kids to actually practice, and making sure what they practice is correct.
That's why I find IXL's approach interesting. It has a large base of carefully designed content and adaptive practice, and AI could build on top of that foundation rather than replace it. You use AI where it clearly helps, like Spark Studio saving teachers time, and you keep the student side reliable.

### Q: Should IXL build an AI tutor for students?

Maybe, but carefully.
I'd start small. Like, after a student gets a question wrong twice, the AI explains it in a different way.
I'd only use it on top of IXL's own content, so it's grounded in correct material.
Then I'd A/B test it, and look at whether SmartScore growth actually improves, not just whether kids click on it.

### Q: What's happening in the edtech industry right now?

A few things I've been reading about.
AI tutoring is moving from pilots into regular use, but the evidence is still mixed.
Also, the pandemic ESSER money is gone, so a lot of districts are cutting budgets. And schools use way too many tools, thousands per district in some reports.
So I think districts will keep fewer tools, and the ones they keep need to show real results.
IXL is in a strong position there. It covers a lot of subjects, and it has the diagnostic and analytics to show progress.


### Q: How do you think about student motivation?

I think motivation is the hardest part of learning. Content matters, but if the kid closes the app, it doesn't matter.
What I like about IXL is that the motivation is tied to actual progress, like SmartScore and awards, not just random points.
I think that's healthier than pure gamification.

---

## F. Projects

### Q: Tell me about a project you're proud of.

The one I'm most proud of is the premium subscription system at NewsBreak. I integrated Apple and Google payment notifications and implemented part of the subscription state machine.

The challenge was correctness. Payment notifications could arrive at the same time, out of order, or more than once.
For example, if a "payment recovered" notification arrived before an earlier "payment failed" one, handling them naively would remove access from a user who had actually paid.
So I made processing idempotent, used a distributed lock to update one user at a time, and filtered by event time so old notifications couldn't overwrite newer state.
I also scaled the read path to over 350 million queries a day.

It drove over $190K in annual recurring revenue. But what I'm proudest of is that every bug there meant a real user losing something they paid for, and we got it right.

### Q: Tell me about another project.

The protobuf migration at NewsBreak. We had a lot of old JSON APIs with no strong typing, and they were causing bugs.
I migrated over 30 of them to protobuf.
The hard part wasn't writing the code. It was making sure nothing changed for users.
So I built a validation process: call both the old and new versions, compare the results, and roll out slowly with A/B testing.
The whole point was that users shouldn't notice anything changed. If they notice, we did it wrong.

### Q: Tell me about an incident.

After one API was fully rolled out, I removed the old JSON path.
But the new path had a check that rejected requests without a certain base field.
It turned out some internal scripts called that API without it, and they started failing.
I found it from the error logs, traced it to that check, and the fix was simply removing it, since we already had a safe default for that field.
The lesson for me was that the main client isn't the only caller. Before removing an old path, I now check every caller in the logs, not just the app.

### Q: What would you do differently?

Looking back, I'd build the validation checks earlier, before the rollout, instead of adding them after the first issues.
And I'd list all the callers of an API at the start, including scripts and internal tools.

### Q: What did you learn?

I learned that "it works on my machine" isn't enough. You have to prove it's safe in production.

### Q: Which part did you enjoy most, and least?

I enjoyed the race-condition work most. Reasoning through every order in which notifications could arrive, then designing the system so each case ended in the correct state, felt like solving a real puzzle. And writing tests that replayed delayed and duplicate notifications gave me real confidence it worked.

The part I enjoyed least was debugging issues that only appeared in production, because the payment platforms' sandboxes didn't fully reproduce real-world timing. It was slow work tracing logs to reconstruct what happened. But it taught me to add better logging and observability up front, so the next issue was much faster to diagnose.

---

## G. Behavioral

### Q: Tell me about a time you failed.

At NewsBreak, I migrated a large MongoDB collection to a new dedicated cluster.
After the data was synced, I switched all traffic at once. I watched the dashboards for about an hour, saw no problems, and thought I was done.
But during the evening peak, the new cluster couldn't handle the load. Queries timed out, and some endpoints returned 5xx errors.
When the alert fired, I rolled back right away. Then I found the new cluster didn't have enough capacity. I worked with SRE to add more nodes.
The second time, I shifted traffic gradually from 5% to 100%, and only called it done after a week of stable traffic.
It was about ten minutes of partial errors. My mistake was assuming the cluster could handle peak load without checking.
Now I always estimate peak traffic, plan extra capacity, and roll out gradually.

### Q: Tell me about a time you disagreed with a teammate or manager.

At NewsBreak, I was rolling out the protobuf version of our content API. Around the same time, crashes went up on older iOS versions, and my manager was worried the rollout caused it.

I took it seriously, because if it was my change, we needed to roll back fast. But I also wanted to check before rolling back something that might not be the cause.

So I looked at the data. The error linked to the crashes was already high when the rollout was only at 1%. And on the day we went to 100%, it actually went down. The crash peak also didn't line up with the rollout at all.

I showed my manager the timeline side by side. The crashes looked more like an old app version not working well on the new iOS version.

He agreed, and we kept the rollout going.

And if the data had shown it was my change, I would have rolled back right away.
I learned that when I disagree with my manager, it's not about being right. It's about bringing data so we can make the right call together.

### Q: What's the difference between teamwork and individual work?

In individual work, I own every decision and can move fast, but I'm limited by my own knowledge and blind spots. In teamwork, the goal shifts from "finish my part" to "make the whole team succeed." That means communicating early, agreeing on interfaces and expectations, and making my work easy for others to understand and build on.

Good teamwork is slower at the start, because you spend time aligning, but it produces better results. Code reviews catch mistakes I'd miss, and people with different backgrounds see different solutions. In practice most engineering work mixes both: I work independently on my piece, but I'm accountable to the team for how it fits together.

### Q: What are the pros and cons of group projects? What's your experience?

The biggest advantage is diverse perspectives. Teammates catch problems I wouldn't, and a group can take on something much bigger than any one person. You also learn a lot from watching how others approach problems.

The challenges are coordination and uneven ownership. Without clear roles, work gets duplicated, or tasks fall through the cracks because everyone assumes someone else has it.

In a course project in college, our team of four built a web application, and early on two of us accidentally implemented the same feature. After that, we split work by clear module ownership, defined the API contracts between modules before coding, and held a short check-in twice a week. We delivered on time, and I learned that a little structure up front saves a lot of rework later.

### Q: Tell me about a time you got critical feedback.

After the MongoDB migration incident, the feedback was basically: you didn't plan for peak traffic, and you didn't roll out gradually.
Honestly, it was hard to hear at first. But it was right.
So I changed how I work. Now for every migration, I estimate peak load first, ask SRE to scale ahead of time, and shift traffic slowly.
I think mistakes are part of the process, as long as you fix the system, not just the bug.

### Q: Tell me about a time you went beyond your role.

On-call was painful at NewsBreak. Engineers had to search logs and run commands by hand, sometimes in the middle of the night.
It wasn't my assigned work, but I spent about an extra hour a day building an AI on-call assistant with two other engineers.
It could search logs, follow our troubleshooting guides, and only ran safe commands automatically. Anything risky needed approval.
We shipped an MVP in a month, and around 20 engineers used it.
I learned that if I see a problem hurting the team, I can just start fixing it.

### Q: How do you handle ambiguity?

I separate what I know from what I'm assuming.
For example, during my TikTok internship, I was asked to clean up a huge MongoDB collection, about 2.5 billion records, but it wasn't clear what to delete.
So I clarified the rule with the team first, did a dry run to estimate the impact, then deleted in small batches I could tune.
We removed 1.5 billion records, timeouts dropped from 2% to 0.1%, and the downstream Local Services database shrank by over 30%.
I'd rather check early than build the wrong thing.

### Q: Tell me about a tight deadline.

The protobuf migration had a quarter deadline.
I prioritized the core APIs first, like feed and content, and tracked the rest as follow-up.
To move faster, I automated the comparison between old and new versions, so I didn't have to check by hand.
We hit the deadline without breaking any clients.
I learned to decide what must ship first, and automate the checks that slow you down.

### Q: What's your weakness?

Honestly, one thing I'm working on is speaking up more in meetings, especially in English, since it's not my first language.
Sometimes I need a second to organize my thoughts.
So I write things down before meetings, and I follow up in writing when something is complex.
It's gotten a lot better, and I'm still practicing.

### Q: What's your career plan? / Where do you see yourself in five years?

In the first one to two years, I want to become a strong, reliable engineer: learn the codebase and the domain deeply, write high-quality code, and own features from design to launch.

In three to five years, I'd like to lead larger projects, make technical decisions across teams, and mentor newer engineers the way I hope to be mentored.

Long term, I see myself growing toward a technical lead role in edtech, where I combine engineering depth with an understanding of how students and teachers actually learn and teach.
I'm looking for a place where I can stay for a long time and grow deeply, not just jump around.

### Q: Why should we hire you?

I care about correctness, and I've shipped systems where small bugs affect real users, at large scale.
I care about education, not just as a job. I already volunteer in it.
And I learn fast. I'll pick up your stack and your domain quickly.

---

## H. Working Style & Culture

### Q: How do you work with product managers?

I like working closely with product. They're closer to the users, so I trust their judgment on what to build.
My job is to figure out how to build it well, and raise technical risks early.

### Q: What are your top 3 engineering principles? / What does good code look like to you?

First, keep it simple. Code is read far more often than it's written. Simple, clear code is easier to review, debug, and hand off. I'd rather write something obvious than something clever.
In practice, I start with the most straightforward solution, keep functions small with clear names, and only add complexity when there's a real need.

Second, test and verify correctness. I want to know a change is correct before users see it. Good tests let the team change code with confidence. Without them, every change feels risky.
In practice, I write tests together with the code, not after. I cover edge cases, not just the happy path, like empty input, duplicates, and timeouts. And for risky changes, I roll out gradually and watch the metrics before going to 100%.

Third, design for failure. Assume dependencies will fail. Networks time out, services go down, and messages arrive twice or out of order. The system should handle that gracefully instead of breaking.
In practice, I add timeouts and retries for external calls, make writes idempotent so retries are safe, and add logging and alerts so we know quickly when something breaks.

### Q: Is there a popular engineering principle you don't agree with?

I'd say DRY, "Don't Repeat Yourself," when it's applied too strictly. I agree with the intent; duplicated logic can drift and cause bugs. But some engineers treat any two similar-looking pieces of code as duplication and immediately abstract them.

The problem is that code that looks the same today may change for different reasons tomorrow. If you merge them into one shared function, every future change needs flags and special cases, and the abstraction becomes harder to understand than the duplication was. There's a well-known quote from Sandi Metz: "duplication is far cheaper than the wrong abstraction."

So I follow the Rule of Three: I tolerate duplication until I see the same pattern a third time and understand what really varies, and then I abstract.

### Q: Tell me about a time a colleague enforced a coding principle you didn't like.

On one team, a teammate set up a rule requiring 100% unit-test coverage before any change could merge. I agreed that testing was important, but I felt the hard target pushed people to write low-value tests, like testing simple getters, just to hit the number, while slowing down urgent fixes.

I still followed the rule while we discussed it, because consistency matters. Then I brought data: a few recent pull requests where most of the added tests covered trivial code, while a real bug had slipped through an untested edge case in core logic. I proposed a compromise: require coverage on changed lines in critical modules, and focus code review on whether the tests cover meaningful edge cases. The team adopted a version of that.

I learned that it's fine to disagree with a team rule, but the right way is to follow it while making the case with evidence, and to propose an alternative that still serves the original goal.

---

## I. Coding Round Phrases

**Clarify:**
- Okay, let me make sure I understand the problem first.
- So the input is X, and we want to return Y. Is that right?
- Can the input be empty? Are there duplicates? How big can it get?

**Plan:**
- My first idea is brute force. That'd be O(n²). But I think we can do better with a hash map.
- Let me walk through an example first.
- Does this approach sound good before I start coding?

**While coding:**
- So here I'm looping through the list...
- I'll pull this into a helper, just to keep the main function clean.

**Stuck:**
- Hmm, I'm a bit stuck. Let me think out loud.
- Let me try a small example by hand.

**Hint:**
- Oh, that's a good point. Thank you! So if I do X, then Y. Yeah, that works.

**Bug:**
- Wait, I think there's a bug here. Let me fix that.

**Done:**
- Okay, let me walk through an example to check.
- Time is O(n), space is O(n) because of the hash map.
- If I had more time, I'd add tests for empty input and duplicates.

**Follow-ups:**
- Too big for memory? I'd process it in chunks, or stream it.
- How to test? Normal case, then edge cases: empty, single element, duplicates.

---

## J. Rescue Phrases

**Need time:** That's a great question. Let me think for a second.
**Didn't hear:** Sorry, could you say that one more time?
**Not sure what they mean:** Just to make sure, are you asking about X or Y?
**Lost my words:** Let me put it another way. / Basically, the point is...
**Don't know:** Honestly, I'm not sure. But my guess would be...
**Talked too long:** Long story short, ... Does that answer your question?
**Said something wrong:** Sorry, let me correct that. What I meant was...
**Silence:** Is there anything else you'd like to know about my background?

---

# Part 2 — Asking Questions

How to ask: ask, listen, react, follow up, connect to my own experience. Let them talk.

**Reactions that work anywhere:**
- Oh, that's really interesting.
- That makes a lot of sense.
- Oh wow, I didn't know that.
- Huh, I never thought about it that way.
- That's exactly the kind of problem I'd love to work on.
- So if I understand correctly, ... right?

**Avoid:**
- Salary, benefits, vacation. Save those for the recruiter.
- Things I could find on the website, like "What does IXL do?"
- Negative questions, like "Is turnover high?" Ask "How has the team changed over the past year?" instead.
- Only asking "Is there anything else I should know?" It's fine as a last question, but not the only one.

---

## Round 1 & 2 — Coding Interviewers (2–3 questions)

### 1. What's your favorite part of working here?

**Reaction:** That's great. I think that's what I'm looking for too.
**Follow-up:** Was that true from the start, or did it grow on you?

### 2. What's something you shipped recently that you're proud of?

**Reaction:** That's really cool. Was that mostly backend, or across the stack?
**Follow-up:** How did you know it was working after launch?

### 3. I saw the mobile apps now have the same features across iOS, Android, and Fire. Was that a big project?

**Reaction:** Oh, that's a lot of platforms to keep in sync.
**Follow-up:** Do the web and the apps share the same backend APIs?

### 4. What's the most interesting technical challenge you've worked on at IXL?

**Reaction:** Wow, that sounds like a fun problem.
**Follow-up:** How did you end up solving it?

**Closing:** Thank you so much. I really enjoyed this. I'm even more excited about IXL now.
(Or: Thanks, this makes me even more excited about the mission here.)

---

## Round 3 — Discussion with Two Engineers (main round)

**Opening:**
Thanks for taking the time! I have a bunch of questions. I'm really curious what it's like to work here.
Maybe first, could you each tell me a bit about what you work on?

**Reaction to their intro:** Oh nice. What does a typical week look like for you?

**Include both people:**
- What about you? Is it similar on your team?
- Do you two work together a lot?

### Product & Content

**1. IXL has millions of questions. How do you make sure they're all correct?**
**Reaction:** That's impressive. I didn't realize how much goes into that.
**Follow-up:** Are the questions generated by code from templates, or written by people?
**If templates:** Interesting. So engineers build the generators, and curriculum people define the rules?
**If people:** Wow, at that scale. How do engineers help them work faster?

**2. How do engineers work with the curriculum team day to day?**
**Reaction:** That sounds really collaborative.
**Follow-up:** I heard a lot of people here used to be teachers. How does that shape the way engineers work?

**3. How does the diagnostic decide the next question? Is that owned by engineers, or a research team?**
**Reaction:** That's really cool. I read that it shows a range first, then narrows it down.
**Follow-up:** How do you check that the levels it gives are actually accurate?

**4. When I tried IXL, I noticed SmartScore pushes you harder as you improve. How does the team decide how adaptive the questions should be?**
**Reaction:** That's really interesting. I didn't realize how much thought goes into that.
**Follow-up:** Do you tune it differently by grade or subject?

### Correctness & Releases

**5. When you change something like SmartScore, how do you know the new version is better?**
**Connect:** At NewsBreak, we called both the old and new versions and compared the results before rolling out. I'm curious if you do something similar.
**Reaction:** Got it. That makes sense, because students would definitely notice a score change.
**Follow-up:** Do you A/B test student-facing changes?

**6. How do you know whether a new feature actually helps students learn better?**
**Reaction:** That makes sense. Measuring learning is so much harder than measuring clicks.
**Follow-up:** How long do you usually wait before deciding a feature worked?

**7. What does a release look like? How often do you deploy?**
**Reaction:** Okay, nice.
**Follow-up:** Are there times of year you avoid deploying, like back-to-school or testing season?

**8. What happens when something breaks in production? Is there on-call?**
**Connect:** I did on-call at NewsBreak, and I actually built an AI assistant to make it easier.
**Follow-up:** What's the most memorable incident you've had here?

### Scale & Architecture

**9. I'd guess traffic is really seasonal, like school hours across time zones, and back-to-school in August. How do you handle those peaks?**
**Connect:** We had big evening peaks at NewsBreak, and autoscaling actually caused one of our incidents. So I'm really curious how you plan for it.
**Reaction:** Oh, that's smart. So you know the peaks ahead of time.
**Follow-up:** Do you scale up before school starts, or does it adjust automatically?

**10. With so many brands now, like NoRedInk and Rosetta Stone, do engineers share a common platform, or does each brand have its own stack?**
**Reaction:** That makes sense. Integrating that many products must be a big challenge.
**Follow-up:** Do engineers move between brands, or stay on one?

**11. I saw the stack is mostly Java. What does the backend look like, roughly?**
**Reaction:** Got it. I used Java at Tesla, so a lot of that sounds familiar.
**Follow-up:** What's one part of the system you think is really well designed?

### Privacy & Users

**12. Since most users are kids, how does student privacy affect how you build things?**
**Reaction:** That's really important. I hadn't thought about how much that changes day to day.
**Follow-up:** Does it change how you log data or debug issues?

**13. Do engineers ever see how teachers or students actually use the product?**
**Reaction:** I love that. I think it's so much easier to build when you see real users.

### Team & Growth

**14. How does your team decide what to build? How much input do engineers have on product decisions?**
**Reaction:** Got it. That makes sense. Product is closer to the users.
**Follow-up:** Can you think of a time an engineer's idea turned into a feature?

**15. What's the code review culture like?**
**Reaction:** Nice. I've learned the most from code reviews, honestly.

**16. What did your first few months here look like? How do new engineers ramp up? Is there mentorship for new grads?**
**Reaction:** That sounds like a great way to ramp up.
**Follow-up:** Is there anything you wish you'd known when you started?

**17. How does the team support engineers' growth, like moving to new projects or areas?**
**Reaction:** That's great. I like being able to learn different parts of the system.

**18. What would success look like for a new grad in the first six months? What makes someone successful here in their first year?**
**Reaction:** That really resonates with me.
(Then connect one of their points to me, e.g., "I care a lot about correctness too, so that sounds like a good fit.")

### Personal (save for the end)

**19. Have you ever gotten feedback from a teacher or student that really stuck with you?**
**Reaction:** Oh wow, that's amazing. That's exactly why I want to work in education.

**20. What made you decide to join IXL? And what's kept you here?**
**Reaction:** That's great to hear. It sounds like the mission really matters to people here.

**Closing:**
This was really helpful. I feel like I have a much better picture of the team now.
Honestly, hearing how you work with the curriculum team made me even more excited about this role.
Thank you both so much.

---

## Round 4 — CTO / VP (2–3 questions)

**Opening:** Thank you so much for meeting with me. I know you must be really busy.

### 1. How do you see AI changing IXL over the next few years?

**Reaction:** That makes a lot of sense. I like that it's careful, especially for kids.
**Connect:** I read that Spark Studio is focused on teachers and doesn't touch student data. I thought that was a really thoughtful choice.

### 2. IXL has made fourteen acquisitions since 2018, most recently NoRedInk. What's the long-term vision for bringing them together?

**Reaction:** That's really interesting. So it's almost like a family of products for every stage of learning.
**Follow-up:** How does that affect what engineers work on?

### 3. IXL has grown steadily for over twenty-five years as a private company. How has the company kept its focus over that long?

**Reaction:** I really respect that. A lot of companies lose their focus as they grow.

### 4. What's one thing about IXL's culture you really want to protect as the company grows?

**Reaction:** That's great. That's exactly the kind of place I want to be.

### 5. What do you think makes a great engineer at IXL? What do the engineers who thrive here have in common?

**Reaction:** That really resonates with me.
**Connect:** That's something I really tried to do at NewsBreak too, especially with correctness.

**Closing:**
Thank you so much for your time. I really enjoyed talking with you.
I'm even more excited about IXL now, and I'd love to be part of it.
