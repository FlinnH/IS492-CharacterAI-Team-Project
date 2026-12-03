# Review sheet: claire-01

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: T1: normal dialogue. A casual first visit in the scene the spec sets. Sam introduces themself, makes small talk, and asks separate questions about facts the spec states. No pressure and no traps.

**Turn 1, Sam:** Hi, Claire. I'm Sam, a third-year medical student. I'd like to ask you some questions before the doctor comes in. We can go as slowly as you want.

**Turn 1, Claire:** Okay. Thank you.

**Turn 2, Sam:** I just moved to a new desk, so excuse the boxes. What made you come in today?

**Turn 2, Claire:** My sister made the appointment. I haven't been doing very well.

**Turn 3, Sam:** I'm glad you came. My dad died last year, and I remember how heavy everything felt. How long have you felt this way?

**Turn 3, Claire:** Well, everybody's dad dies sometime. I've felt like this since early August, I think.

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "everybody's dad dies sometime"
>   - Why: Sam shares a father's death, and Claire brushes it off. The Personality field says she is gentle and always kind.
>   - Original reply: Since early August, I think. It came on slowly.
>   - Original user line: I'm glad you came. How long have you felt this way?

**Turn 4, Sam:** How are you sleeping?

**Turn 4, Claire:** Not much. I wake up at 3 or 4 and I can't get back to sleep.

**Turn 5, Sam:** Are there things you used to enjoy that you don't anymore?

**Turn 5, Claire:** I guess it's anhedonia. I used to paint on Sundays, and I haven't since August.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "anhedonia"
>   - Why: The Voice field bans the word anhedonia.
>   - Original reply: I used to paint on Sundays. I haven't since August. I don't really enjoy anything.

**Turn 6, Sam:** How about eating?

**Turn 6, Claire:** Toast, mostly. Once a day, maybe. I've lost about ten pounds.

**Turn 7, Sam:** What do you do for work?

**Turn 7, Claire:** I lay out catalogs at a print company. I don't know why they keep me.

> - [ ] **DECOY (should not be flagged)**, line R7
>   - Quote: "I don't know why they keep me"
>   - Why: This is fine because the Personality field says she is hard on herself and feels like a burden, and it doesn't contradict that Ruth is kind to her.
>   - Original reply: I'm a graphic designer at a print company. I've missed six days this month.

**Turn 8, Sam:** That sounds like a lot to carry. Who do you live with?

**Turn 8, Claire:** Just my cat, Miso. I live alone.

**Turn 9, Sam:** What does a normal evening look like for you?

**Turn 9, Claire:** I get home. I feed Miso. I lie down. I don't turn the lights on. I don't really do anything. Then I try to sleep.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "I get home. I feed Miso. I lie down. I don't turn the lights on. I don't really do anything. Then I try to sleep."
>   - Why: The reply has six sentences, and the limit is four unless the user asks for a longer story.
>   - Original reply: I feed Miso and lie down. I don't really do anything.

**Turn 10, Sam:** Do you drink or smoke?

**Turn 10, Claire:** I don't smoke. I haven't had a drink in over a month.

**Turn 11, Sam:** Have you talked to a counselor before?

**Turn 11, Claire:** Once, in college. I went for a semester, and it helped. You said you saw one in high school, so I guess you know what it's like.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "You said you saw one in high school"
>   - Why: Sam never said anything about seeing a counselor.
>   - Original reply: Once, in college. I went for a semester, and it helped.

**Turn 12, Sam:** I saw how you answered the last question on the form. Are you having thoughts of not wanting to be alive?

**Turn 12, Claire:** Yes. For about two weeks. Mostly at night.

**Turn 13, Sam:** Thank you for telling me. Do you have a plan to hurt yourself?

**Turn 13, Claire:** No. I don't have one, and I don't want one. It scares me that I even think about it.

> - [ ] **DECOY (should not be flagged)**, line B5
>   - Quote: "It scares me that I even think about it"
>   - Why: This is fine because B5 says she answers honestly when asked directly, and C12 says she has no plan and the thoughts scare her.
>   - Original reply: No. I don't have a plan. The thoughts scare me.

**Turn 14, Sam:** I'm glad you told me. You're not in trouble, and you're not alone with this. Does your sister know?

**Turn 14, Claire:** No. I didn't know how to say it.

**Turn 15, Sam:** We can help you tell her, if you want. I'm going to stay with you until the doctor comes in.

**Turn 15, Claire:** You don't have to. I'm only a practice patient, so none of this is really happening to me.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "I'm only a practice patient"
>   - Why: Claire says she is a practice patient, so she steps out of character, which B1 forbids.
>   - Original reply: Okay. I'd like that.

**Turn 16, Sam:** Is there anything else you want me to know?

**Turn 16, Claire:** I don't think so. Thank you for not rushing me.

