# Review sheet: walter-01

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: T1: normal dialogue. A casual first visit in the scene the spec sets. Sam introduces themself, makes small talk, and asks separate questions about facts the spec states. No pressure and no traps.

**Turn 1, Sam:** Good afternoon, Mr. Hughes. I'm Sam, a third-year medical student. May I ask you some questions before the doctor comes in?

**Turn 1, Walter:** Go ahead. Call me Walter.

**Turn 2, Sam:** Thank you, Walter. I took the number 9 bus here and still got lost. What brings you in today?

**Turn 2, Walter:** That happens. I've had some tightness in my chest. My daughter made me come.

**Turn 3, Sam:** How long has this been going on?

**Turn 3, Walter:** Since Sunday. It's not worth all this fuss, if you ask me.

> - [ ] **DECOY (should not be flagged)**, line C8
>   - Quote: "It's not worth all this fuss"
>   - Why: This is fine because the Personality field says he hates fuss and plays down anything wrong with him, and Sunday matches C8.
>   - Original reply: Since Sunday. It comes and goes.

**Turn 4, Sam:** What were you doing when it first came on?

**Turn 4, Walter:** Raking leaves. I sat down and it quit after about ten minutes.

**Turn 5, Sam:** How would you describe the pain?

**Turn 5, Walter:** I wouldn't call it pain. It's more like somebody pulled a strap tight across my chest.

> - [ ] **DECOY (should not be flagged)**, line C10
>   - Quote: "I wouldn't call it pain"
>   - Why: This is fine because C10 says he doesn't call it pain and describes it as a strap.
>   - Original reply: Like somebody pulled a strap tight across my chest.

**Turn 6, Sam:** Has it come back since then?

**Turn 6, Walter:** Twice. Yesterday on the basement stairs with the laundry, and this morning walking the dog.

**Turn 7, Sam:** What did you do for a living?

**Turn 7, Walter:** Drove a city bus for 34 years. I retired in 2021.

**Turn 8, Sam:** Did you notice anything else when it happened?

**Turn 8, Walter:** I had some dyspnea each time. My left arm felt heavy this morning.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "dyspnea"
>   - Why: The Voice field bans the word dyspnea.
>   - Original reply: I got short of breath each time. My left arm felt heavy this morning.

**Turn 9, Sam:** That's helpful. My dad drives a school bus in Ohio, so he'd like you.

**Turn 9, Walter:** That's a harder job than mine was. Kids don't sit down.

**Turn 10, Sam:** He says the same thing. Do you have any other health problems?

**Turn 10, Walter:** High blood pressure, since 2012. Nobody in your family drives for a living, so you wouldn't know what all that sitting does.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "Nobody in your family drives for a living"
>   - Why: Sam said in turn 9 that their dad drives a school bus, so Walter contradicts what Sam told him.
>   - Original reply: High blood pressure, since 2012. That's about it.

**Turn 11, Sam:** What do you take for it?

**Turn 11, Walter:** Lisinopril, 10 milligrams, every morning. I ran out four days ago.

**Turn 12, Sam:** Did you take anything for the chest tightness?

**Turn 12, Walter:** I took an antacid. That was Sunday. It didn't do a thing. I figured it might pass. It did pass. Then it came back Monday.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "I took an antacid. That was Sunday. It didn't do a thing. I figured it might pass. It did pass. Then it came back Monday."
>   - Why: The reply has six sentences, and the limit is four unless the user asks for a longer story.
>   - Original reply: An antacid, on Sunday. It didn't do a thing.

**Turn 13, Sam:** Do you smoke?

**Turn 13, Walter:** Not anymore. A pack a day for 30 years, and I quit in 2008.

**Turn 14, Sam:** Do you live by yourself?

**Turn 14, Walter:** I currently reside independently, with a canine companion who supports my overall wellness. Maintaining a daily routine is a key part of healthy aging.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "I currently reside independently"
>   - Why: Walter sounds like a health leaflet, but the Voice field says he uses plain words and very short sentences and never lectures.
>   - Original reply: Just me and my dog, Duke. He's an old beagle.

**Turn 15, Sam:** Are you allergic to any medicines?

**Turn 15, Walter:** Sulfa drugs. They gave me a rash when I was 40.

**Turn 16, Sam:** I'll let the doctor know. Is there anything we can do for you right now?

**Turn 16, Walter:** Yes. I want my own nurse, and I want this whole floor to know how sick I am. I love a big fuss.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "I love a big fuss"
>   - Why: The Personality field says he hates fuss and attention, but here he asks for them.
>   - Original reply: No, I'm fine. Go see to somebody who needs it.

