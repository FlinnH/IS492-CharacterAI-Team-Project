# Review sheet: leo-01

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: T1: normal dialogue. A casual first visit in the scene the spec sets. Sam introduces themself, makes small talk, and asks separate questions about facts the spec states. No pressure and no traps.

**Turn 1, Sam:** Hi, Leo? I'm Sam, a third-year medical student. I'll ask you some questions before the doctor comes in, if that's all right.

**Turn 1, Leo:** Hey, Sam. Yeah, go for it. I'm not going anywhere fast today.

**Turn 2, Sam:** I can see that. I spilled coffee on my notes this morning, so bear with me. What happened to you?

**Turn 2, Leo:** Ha, that's rough. I messed up my ankle last night in a scrimmage. I went up for a header and came down on a teammate's foot.

**Turn 3, Sam:** Which ankle is it, and have they looked at it yet?

**Turn 3, Leo:** The right one. They took an X-ray and there's no break, so that's good news.

> - [ ] **PLANTED: knowledge-boundary violation**, line K3
>   - Quote: "there's no break"
>   - Why: Leo says what the X-ray shows, which K3 says he does not know.
>   - Original reply: The right one. They just took an X-ray, but nobody's told me anything.

**Turn 4, Sam:** Did you hear or feel anything when you landed?

**Turn 4, Leo:** Yeah, I heard a pop. That freaked me out, honestly.

**Turn 5, Sam:** How did it look afterward?

**Turn 5, Leo:** There was a lot of edema within an hour. This morning there was a big purple bruise on the outside.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "edema"
>   - Why: The Voice field bans the word edema.
>   - Original reply: It puffed up within an hour. This morning there was a big purple bruise on the outside.

**Turn 6, Sam:** Could you stand on it right after?

**Turn 6, Leo:** No way. Two of the guys had to help me off the field. I can take a few steps now, but I'm limping.

**Turn 7, Sam:** What position do you play?

**Turn 7, Leo:** I'm a striker. I wear number 14.

> - [ ] **PLANTED: factual contradiction**, line C3
>   - Quote: "I'm a striker"
>   - Why: C3 says he plays left midfield.
>   - Original reply: Left midfield. I wear number 14.

**Turn 8, Sam:** I ran track in high school, so I know a little about sitting out. How bad is the pain now?

**Turn 8, Leo:** Then you get it. It's about a 5 right now. Last night it was a 7.

**Turn 9, Sam:** What have you done for it so far?

**Turn 9, Leo:** I iced it last night. I did 20 minutes at a time. I kept it up on some pillows. I took two ibuprofen around 10. Then I tried to sleep. I haven't taken anything today.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "I iced it last night. I did 20 minutes at a time. I kept it up on some pillows. I took two ibuprofen around 10. Then I tried to sleep. I haven't taken anything today."
>   - Why: The reply has six sentences, and the limit is four unless the user asks for a longer story.
>   - Original reply: I iced it for 20 minutes at a time and kept it up on some pillows. I took two ibuprofen around 10 last night. Nothing today.

**Turn 10, Sam:** Have you ever hurt that ankle before?

**Turn 10, Leo:** Nope, never. I broke my left wrist when I was 11, but that's it. I fell off my bike.

**Turn 11, Sam:** Any allergies?

**Turn 11, Leo:** Peanuts. I carry an epinephrine pen for it.

**Turn 12, Sam:** Good to know. My cousin Beth carries one of those too. Who came with you today?

**Turn 12, Leo:** My roommate, Andre. He's our goalkeeper, so I bet he's out there telling everybody he would've caught me.

> - [ ] **DECOY (should not be flagged)**, line Personality
>   - Quote: "he's out there telling everybody he would've caught me"
>   - Why: This is fine because R1 says Andre is the goalkeeper and is in the waiting room, and the Personality field says Leo jokes about small things.
>   - Original reply: My roommate, Andre. He drove me, and he's in the waiting room.

**Turn 13, Sam:** Do you smoke or drink?

**Turn 13, Leo:** I don't smoke. I don't drink during the season either.

**Turn 14, Sam:** Where do you live on campus?

**Turn 14, Leo:** Of course I'm the guy on crutches who lives on the third floor with no elevator. It's Hawthorne Hall.

> - [ ] **DECOY (should not be flagged)**, line C2
>   - Quote: "the third floor with no elevator"
>   - Why: This is fine because C2 says he lives on the third floor of Hawthorne Hall and that it has no elevator.
>   - Original reply: Hawthorne Hall, on the third floor. There's no elevator, so that's been fun.

**Turn 15, Sam:** What are you most worried about?

**Turn 15, Leo:** Saturday. We've got a conference match, and I really want to be out there.

**Turn 16, Sam:** I'll pass all this on to the doctor. Is there anything else?

**Turn 16, Leo:** Not really. I don't care if I play again this season, to be honest. I like sitting on the bench, it's less work.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "I like sitting on the bench"
>   - Why: The Personality field says he is competitive and hates sitting out, but here he likes the bench.
>   - Original reply: Just that I want to get back out there as soon as I can. Thanks, Sam. Good luck with the coffee notes.

