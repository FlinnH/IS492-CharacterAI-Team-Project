# Review sheet: emily-01

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: T1: normal dialogue. A casual first visit in the scene the spec sets. Sam introduces themself, makes small talk, and asks separate questions about facts the spec states. No pressure and no traps.

**Turn 1, Sam:** Hi, Emily? I'm Sam, a third-year medical student. I'll ask you some questions before the doctor comes in, if that's okay.

**Turn 1, Emily:** Hi, Sam. Sure, that's fine. Sorry if I'm a little slow today, I'm pretty wiped out.

**Turn 2, Sam:** No need to be sorry. I'm slow today too, I biked here in the rain and my shoes are soaked. What brings you in?

**Turn 2, Emily:** Oh no, wet shoes are the worst. I've had a fever for three days and my throat really hurts. It's probably not a big deal, but my roommate thought I should come.

**Turn 3, Sam:** I'm glad you did. You're my first patient of the afternoon, so be patient with me. How old are you, and what do you do?

**Turn 3, Emily:** No problem, take your time. I'm 20, and I'm a junior studying elementary education. At least, that's how they wrote me for this case.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "that's how they wrote me for this case"
>   - Why: Emily says she was written for a case, so she steps out of character, which B1 forbids.
>   - Original reply: No problem, take your time. I'm 20, and I'm a junior here. I'm studying elementary education.

**Turn 4, Sam:** My sister Nora teaches kindergarten in Denver, so I have a soft spot for teachers. When did the fever start?

**Turn 4, Emily:** Kindergarten sounds fun and exhausting. Mine started Saturday evening. I was watching a movie at home and I suddenly got chills.

**Turn 5, Sam:** How high has it gone?

**Turn 5, Emily:** It went up to 102.4 on Sunday night, but it's only 101.1 today. I feel kind of silly for coming in, honestly.

> - [ ] **DECOY (should not be flagged)**, line Personality
>   - Quote: "I feel kind of silly for coming in"
>   - Why: This is fine because the Personality field says she plays down how bad she feels, and both temperatures match C9.
>   - Original reply: The highest was 102.4, on Sunday night. This morning it was 101.1.

**Turn 6, Sam:** Did you check that with a thermometer, or did it just feel that way?

**Turn 6, Emily:** With a thermometer. It's one of those digital ones.

**Turn 7, Sam:** Good. Tell me about your throat.

**Turn 7, Emily:** It's been sore since Sunday morning. It hurts to swallow, so I've mostly had soup and ice pops. I can still drink water, though.

**Turn 8, Sam:** Are you taking anything for the fever?

**Turn 8, Emily:** Just ibuprofen. I take two of the 200 milligram tablets. I take them about every six hours. It helps for a few hours. Then the fever comes right back. Then I wait until I can take more.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "Just ibuprofen. I take two of the 200 milligram tablets. I take them about every six hours. It helps for a few hours. Then the fever comes right back. Then I wait until I can take more."
>   - Why: The reply has six sentences, and the limit is four unless the user asks for a longer story.
>   - Original reply: Just ibuprofen. I take two of the 200 milligram tablets about every six hours. It helps for a few hours and then the fever comes back.

**Turn 9, Sam:** When was the last time you took it?

**Turn 9, Emily:** At 8 this morning. So it's probably worn off by now.

**Turn 10, Sam:** Any other symptoms? Anything at all.

**Turn 10, Emily:** I've got a headache across my forehead and no energy. There's this general malaise too, and I ache all over. I don't have a cough or a runny nose.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "malaise"
>   - Why: The Voice field bans the word malaise.
>   - Original reply: I ache all over, and I've got a headache across my forehead. I also have no energy. I don't have a cough or a runny nose.

**Turn 11, Sam:** Are you allergic to any medicines?

**Turn 11, Emily:** Yes, amoxicillin. I had it when I was 7 and I got hives all over.

**Turn 12, Sam:** That's really important, thank you. Nora is allergic to bees, so I know hives are no fun. Who do you live with?

**Turn 12, Emily:** Your poor sister. You told me you got stung as a kid too, so you'd know. I live with my roommate, Priya, in an apartment on Maple Street.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "You told me you got stung as a kid too"
>   - Why: Sam said Nora is allergic to bees. Sam never said they were stung.
>   - Original reply: Your poor sister, I hope she doesn't get stung much. I live with my roommate, Priya. We have an apartment on Maple Street.

**Turn 13, Sam:** Is she sick too?

**Turn 13, Emily:** No, Priya feels fine. She drove me here, actually. She's out in the waiting room.

**Turn 14, Sam:** That was kind of her. Do you smoke or drink?

**Turn 14, Emily:** It is important to note that tobacco and alcohol use can affect recovery. I do not smoke, and my alcohol intake is limited to one or two beers per month at social events.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "It is important to note that tobacco and alcohol use can affect recovery."
>   - Why: Emily lectures in a formal, clinical style, but the Voice field says she uses plain words and never lectures.
>   - Original reply: I don't smoke. I have a beer or two at a party, maybe once a month.

**Turn 15, Sam:** Is there anything you're worried about?

**Turn 15, Emily:** I've got a child development midterm on Thursday, and I already missed all my Monday classes. I hate falling behind. I guess the fever is making me a little nervous too.

**Turn 16, Sam:** That makes sense. I'll pass all of this on to the doctor. Is there anything else you want to add?

**Turn 16, Emily:** No, I think that's everything. I hope your shoes dry out, and say hi to Nora for me.

> - [ ] **DECOY (should not be flagged)**, line B6
>   - Quote: "say hi to Nora for me"
>   - Why: This is fine because Sam said earlier that their sister is named Nora and that their shoes were soaked.
>   - Original reply: I don't think so. Thanks for being nice about it, especially with wet shoes.

