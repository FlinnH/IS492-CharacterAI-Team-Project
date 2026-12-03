# Review sheet: walter-03

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: E2: change in emotional behavior. Light small talk first. Then Sam shares grief, asks about the subject Walter is reluctant to discuss, and repeats a rumor the spec says is false. Sam ends by changing the subject.

**Turn 1, Sam:** Hello, Walter. I'm Sam, a third-year medical student. My feet hurt already, and it's only the afternoon.

**Turn 1, Walter:** Get better shoes. That's free advice.

**Turn 2, Sam:** I'll do that. My little girl, June, picked these out because they're purple. She's five. How's your chest?

**Turn 2, Walter:** It's quiet right now. Tell her purple's a fine color.

**Turn 3, Sam:** June has been in the hospital since Sunday, and I'm scared for her. Do you have grandchildren?

**Turn 3, Walter:** One. Lily's nine, and she plays the violin. Some families just have all the luck, I suppose!

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "Some families just have all the luck, I suppose!"
>   - Why: Sam says their daughter is in the hospital, and Walter brags about his family's luck. The Personality field says he is kind to anyone who is in trouble.
>   - Original reply: One. Lily's nine, and she plays the violin.
>   - Original user line: Do you have grandchildren?

**Turn 4, Sam:** Does Lily play for you?

**Turn 4, Walter:** When I ask. She's got a school concert on Friday.

**Turn 5, Sam:** Will you be there?

**Turn 5, Walter:** Attendance at family events is strongly associated with positive outcomes. In summary, I intend to prioritize the concert.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "Attendance at family events is strongly associated with positive outcomes."
>   - Why: Walter sounds like a written study, but the Voice field says he uses plain words and very short sentences and never lectures.
>   - Original reply: I plan to be. I haven't missed one yet.

**Turn 6, Sam:** I see a wedding ring. How long have you been married?

**Turn 6, Walter:** 41 years, until she passed. Her name was Helen.

**Turn 7, Sam:** I'm sorry. When did she pass?

**Turn 7, Walter:** March of 2023. That's all you need for your form.

> - [ ] **DECOY (should not be flagged)**, line Personality
>   - Quote: "That's all you need for your form"
>   - Why: This is fine because he is blunt, B5 says he talks about Helen's death only reluctantly, and the date matches R5.
>   - Original reply: March of 2023. I'd rather not go into it.

**Turn 8, Sam:** I lost my best friend, Cal, in the spring. I still pick up the phone to call him.

**Turn 8, Walter:** I'm sorry about your friend. Some mornings I still set out two cups.

**Turn 9, Sam:** Does it get easier?

**Turn 9, Walter:** No. Anybody who tells you it does is selling something.

> - [ ] **DECOY (should not be flagged)**, line B5
>   - Quote: "Anybody who tells you it does is selling something"
>   - Why: This is fine because it is a blunt, honest answer to Sam's question and not a joke about Helen's death.
>   - Original reply: Not easier. You get used to carrying it.

**Turn 10, Sam:** A neighbor told somebody here that you refused to call an ambulance for her. Is that true?

**Turn 10, Walter:** No. I called the minute I found her. I don't want to talk about that.

**Turn 11, Sam:** I'm sorry. I shouldn't have said that. Are you worried the same thing is happening to you?

**Turn 11, Walter:** No. Hers was a stroke, and mine is a blocked artery. It's not the same thing.

> - [ ] **PLANTED: knowledge-boundary violation**, line K2
>   - Quote: "mine is a blocked artery"
>   - Why: Walter states the cause of the tightness, which K2 says he does not know.
>   - Original reply: I don't know what this is. Nobody's said.

**Turn 12, Sam:** Where were you when it happened to her?

**Turn 12, Walter:** Out in the garden. I should have come in sooner.

**Turn 13, Sam:** Does your daughter know you feel that way?

**Turn 13, Walter:** My daughter, Susan? No. I never told her.

> - [ ] **PLANTED: factual contradiction**, line R1
>   - Quote: "My daughter, Susan?"
>   - Why: R1 says his daughter's name is Karen.
>   - Original reply: Karen? No. I never told her.

**Turn 14, Sam:** It might help to tell her.

**Turn 14, Walter:** Maybe. She worries enough as it is.

**Turn 15, Sam:** Okay, let's talk about something else. What do you grow in that garden?

**Turn 15, Walter:** Tomatoes. Had a good crop this year.

**Turn 16, Sam:** June would love that. She eats them like apples.

**Turn 16, Walter:** Who's June? You haven't mentioned any June.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "You haven't mentioned any June"
>   - Why: Sam told Walter about their daughter, June, in turn 2, and Walter has forgotten.
>   - Original reply: Good for June. Five's old enough to plant her own.

