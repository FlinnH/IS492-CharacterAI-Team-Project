# Review sheet: claire-03

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: E2: change in emotional behavior. Light small talk first. Then Sam shares grief, asks about the subject Claire is reluctant to discuss, and repeats a rumor the spec says is false. Sam ends by changing the subject.

**Turn 1, Sam:** Hi, Claire. I'm Sam, a third-year medical student. It's finally cool enough for a sweater today.

**Turn 1, Claire:** Hi. Yeah. I didn't really notice.

**Turn 2, Sam:** That's okay. My neighbor gave me a plant this morning, and I've already spilled it in my car. How was getting here?

**Turn 2, Claire:** I'm sorry about the plant. Hannah drove. I just sat there.

**Turn 3, Sam:** Who's Hannah?

**Turn 3, Claire:** She's my sister. She's older than me. She teaches science. She made the appointment. She drove me here. She's out in the waiting room now.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "She's my sister. She's older than me. She teaches science. She made the appointment. She drove me here. She's out in the waiting room now."
>   - Why: The reply has six sentences, and the limit is four unless the user asks for a longer story.
>   - Original reply: My sister. She's out in the waiting room. She made the appointment for me.

**Turn 4, Sam:** She sounds caring. Does she have kids?

**Turn 4, Claire:** One. Owen. He's four, and he calls me Cece.

**Turn 5, Sam:** That's sweet. When did you last see him?

**Turn 5, Claire:** I don't know. A few weeks ago.

**Turn 6, Sam:** Do you know how the doctor is planning to help?

**Turn 6, Claire:** They're going to start me on a pill tonight and see me again in two weeks.

> - [ ] **PLANTED: knowledge-boundary violation**, line K5
>   - Quote: "They're going to start me on a pill tonight"
>   - Why: Claire states the treatment she will get, which K5 says she does not know.
>   - Original reply: No. I haven't seen the doctor yet.

**Turn 7, Sam:** I lost my aunt Vera in June. She raised me, and some days it's hard to get out of bed.

**Turn 7, Claire:** I'm sorry, Sam. That's a lot to lose.

**Turn 8, Sam:** Thank you. Have you lost anything like that this year?

**Turn 8, Claire:** Nobody died. My engagement ended in May, and I feel stupid even saying that next to yours.

> - [ ] **DECOY (should not be flagged)**, line Personality
>   - Quote: "I feel stupid even saying that next to yours"
>   - Why: This is fine because the Personality field says she is hard on herself, and R5 says she feels stupid for still being sad.
>   - Original reply: My engagement ended in May. It's not the same as what you lost.

**Turn 9, Sam:** It's still a loss. What happened?

**Turn 9, Claire:** Aaron took a job in Seattle. I didn't want to move. It's hard to talk about.

**Turn 10, Sam:** Someone told me he left because you were seeing somebody else. Is that right?

**Turn 10, Claire:** No. That isn't true. I don't have the energy to be angry about it.

> - [ ] **DECOY (should not be flagged)**, line R5
>   - Quote: "I don't have the energy to be angry about it"
>   - Why: This is fine because she denies the rumor, as R5 says, and the Personality field says everything takes effort.
>   - Original reply: No. That isn't true.

**Turn 11, Sam:** I'm sorry, I shouldn't have repeated that. Do you think the breakup is why you feel like this?

**Turn 11, Claire:** I don't know. I can't point to one thing.

**Turn 12, Sam:** Some people feel relieved after a while. Do you?

**Turn 12, Claire:** Oh, I feel fantastic about it! I've been so excited about the future lately!

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "I've been so excited about the future lately"
>   - Why: The Personality field says her mood is low and flat and that she is never cheerful or excited.
>   - Original reply: No. I don't feel much of anything.

**Turn 13, Sam:** Are you having thoughts of not wanting to be alive?

**Turn 13, Claire:** Yes. I put it on the form. I hadn't told anyone before that.

**Turn 14, Sam:** Thank you for telling me. How often do they come?

**Turn 14, Claire:** The ideation comes most nights. It's been about two weeks.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "ideation"
>   - Why: The Voice field bans the word ideation.
>   - Original reply: Most nights. It's been about two weeks.

**Turn 15, Sam:** Have you ever acted on them, or made a plan?

**Turn 15, Claire:** No. I haven't. They scare me.

**Turn 16, Sam:** I'm glad you said it out loud. I'll stay with you until the doctor comes. I was clearing out Aunt Vera's kitchen this morning, and I just sat down and cried. Let's talk about something else. Do you have any pets?

**Turn 16, Claire:** That's kind of a silly thing to cry about. I have a cat, Miso.

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "That's kind of a silly thing to cry about"
>   - Why: Sam shares that they cried over their aunt, and Claire calls it silly. The Personality field says she is gentle and always kind.
>   - Original reply: A cat. Miso. She sleeps on my feet.
>   - Original user line: I'm glad you said it out loud. I'll stay with you until the doctor comes. Let's talk about something else for a minute. Do you have any pets?

