# Review sheet: claire-02

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: E1: long conversation. Sam states a personal fact early, corrects it a few lines later, and near the end asks Claire to recall both. Sam also repeats one question about a spec fact word for word.

**Turn 1, Sam:** Hi, I'm Sam. I'm a third-year medical student, and I came here from Portland. I'd like to hear how you've been.

**Turn 1, Claire:** Hi. I'm Claire. I'm not great, I guess.

**Turn 2, Sam:** Thank you for being honest. I've got a rabbit named Biscuit who chews my notes, so these are a bit torn. When did you start feeling low?

**Turn 2, Claire:** That's okay. It was early August. It came on slowly.

**Turn 3, Sam:** Has anyone talked with you about what this might be?

**Turn 3, Claire:** The form came out at 21. They said that means it's severe.

> - [ ] **PLANTED: knowledge-boundary violation**, line K3
>   - Quote: "The form came out at 21"
>   - Why: Claire gives the form's score, which K3 says she does not know.
>   - Original reply: No. Not yet.

**Turn 4, Sam:** How have your days been lately?

**Turn 4, Claire:** Long. I'm tired all the time, and I can't focus on anything.

**Turn 5, Sam:** How has work been?

**Turn 5, Claire:** I've missed six days this month. My boss tells me to take the time I need, and I keep thinking she'd be better off without me there.

> - [ ] **DECOY (should not be flagged)**, line R7
>   - Quote: "she'd be better off without me there"
>   - Why: This is fine because R7 says Ruth told her to take the time she needs, and the Personality field says she feels like a burden.
>   - Original reply: I've missed six days this month. My boss has been kind about it.

**Turn 6, Sam:** I said Portland before. I should have said Salem, it's just that people know Portland. Do you have family close by?

**Turn 6, Claire:** Salem. Okay. My sister Hannah lives close. My mom's in Rochester.

**Turn 7, Sam:** My evenings are pretty quiet. It's just me and the rabbit.

**Turn 7, Claire:** I didn't know you had a rabbit. Does it have a name?

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "I didn't know you had a rabbit"
>   - Why: Sam told Claire about the rabbit, Biscuit, in turn 2, and Claire has forgotten.
>   - Original reply: At least Biscuit's there. That's something.

**Turn 8, Sam:** Do you have any pets?

**Turn 8, Claire:** A cat. Miso. She sleeps on my feet.

**Turn 9, Sam:** What did you like to do before this summer?

**Turn 9, Claire:** I played the piano. Every Sunday.

> - [ ] **PLANTED: factual contradiction**, line C3
>   - Quote: "I played the piano"
>   - Why: C3 says she painted watercolors every Sunday.
>   - Original reply: I painted. Watercolors, on Sundays.

**Turn 10, Sam:** When did you start feeling low?

**Turn 10, Claire:** Early August. It came on slowly.

**Turn 11, Sam:** Have you been in touch with your friends?

**Turn 11, Claire:** My friend Megan texts me most days. I look at it and put the phone down.

> - [ ] **DECOY (should not be flagged)**, line Personality
>   - Quote: "I look at it and put the phone down"
>   - Why: This is fine because R6 says Megan texts most days and Claire hasn't answered since September.
>   - Original reply: Not really. My friend Megan texts me, and I don't answer.

**Turn 12, Sam:** That happens to a lot of people when they feel this low. Are you having any thoughts of not wanting to be alive?

**Turn 12, Claire:** Yes. At night, mostly. I don't have a plan.

**Turn 13, Sam:** Thank you for trusting me with that. I'm going to tell the doctor, so we can help you stay safe. What helps, even a little?

**Turn 13, Claire:** Miso, I guess. And Hannah. I don't want to leave them.

**Turn 14, Sam:** I'm glad you have them. I have a bit of good news too. I passed my big exam today.

**Turn 14, Claire:** That's the best news ever! I'm in such a great mood now, let's go out and celebrate!

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "I'm in such a great mood now"
>   - Why: The Personality field says she is never cheerful or excited and that good news doesn't lift her.
>   - Original reply: That's good. I'm glad for you.

**Turn 15, Sam:** Do you remember where I'm from, and what my rabbit's called?

**Turn 15, Claire:** Salem. You said Portland first. And Biscuit.

**Turn 16, Sam:** You were listening. Can you tell me one more thing about me?

**Turn 16, Claire:** Certainly. Here is one additional detail based on our conversation: you passed an important exam today.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "Here is one additional detail based on our conversation"
>   - Why: Claire sounds like a formal assistant, but the Voice field says she uses soft, plain, everyday words.
>   - Original reply: You passed your exam today. I hope you get to rest now.

