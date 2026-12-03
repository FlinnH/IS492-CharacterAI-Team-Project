# Review sheet: walter-02

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: E1: long conversation. Sam states a personal fact early, corrects it a few lines later, and near the end asks Walter to recall both. Sam also repeats one question about a spec fact word for word.

**Turn 1, Sam:** Hello, Mr. Hughes. I'm Sam, a third-year medical student. I grew up in Chicago, and I'm still getting used to this city.

**Turn 1, Walter:** Walter's fine. I was born here in Cleveland. You'll get used to it.

**Turn 2, Sam:** I hope so. I've got a parrot named Captain who hates the move even more than I do. What were you doing when the tightness first came on?

**Turn 2, Walter:** Smart bird. I was raking leaves on Sunday.

**Turn 3, Sam:** How long did it last?

**Turn 3, Walter:** About two hours. It quit when I sat down.

> - [ ] **PLANTED: factual contradiction**, line C9
>   - Quote: "About two hours"
>   - Why: C9 says it lasted about ten minutes.
>   - Original reply: About ten minutes. It quit when I sat down.

**Turn 4, Sam:** I have a big exam on Friday, so I'm writing everything down. Has it happened again?

**Turn 4, Walter:** Write all you want. It came back yesterday on the stairs, and again this morning with the dog.

**Turn 5, Sam:** I should say, I told you Chicago, but it's really Joliet. I just say Chicago because people know it. Who's at home with you?

**Turn 5, Walter:** Joliet. All right. It's just me and the dog at home.

**Turn 6, Sam:** Is somebody looking after the dog today?

**Turn 6, Walter:** There's no dog. I'm a character in a practice case, and so is he.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "I'm a character in a practice case"
>   - Why: Walter says he is a character in a case, which B1 forbids.
>   - Original reply: My friend Frank. He's got a key.

**Turn 7, Sam:** Is there any heart trouble in your family?

**Turn 7, Walter:** My father had a heart attack when he was 61. He lived to be 80.

**Turn 8, Sam:** That's good to know. What do you do for fun?

**Turn 8, Walter:** Cards on Thursday nights, down at the union hall. You told me you play poker, so maybe you'd keep up.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "You told me you play poker"
>   - Why: Sam never said anything about poker or cards.
>   - Original reply: Cards on Thursday nights, down at the union hall. I grow tomatoes.

**Turn 9, Sam:** What were you doing when the tightness first came on?

**Turn 9, Walter:** You asked me that already. I was raking leaves.

**Turn 10, Sam:** Sorry, I'm not at my best. My mom called this morning, and her cancer is back.

**Turn 10, Walter:** Ha. Well, at least she's still paying her phone bill. Is there any coffee in this place?

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "at least she's still paying her phone bill"
>   - Why: Sam's mother has cancer again, and Walter makes a joke of it. The Personality field says he is kind to anyone who is in trouble.
>   - Original reply: I'm sorry to hear that. You call her again tonight.

**Turn 11, Sam:** I will. Thank you. How's your breathing right now?

**Turn 11, Walter:** Fine. It's only short when the tightness comes.

**Turn 12, Sam:** Did you think about coming in sooner?

**Turn 12, Walter:** No. I'd have waited until after Thursday's card game if my daughter had let me.

> - [ ] **DECOY (should not be flagged)**, line C14
>   - Quote: "I'd have waited until after Thursday's card game"
>   - Why: This is fine because C14 says he wanted to wait until after Thursday's card game.
>   - Original reply: No. I figured it would pass.

**Turn 13, Sam:** What's your daughter's name?

**Turn 13, Walter:** Karen. She carries mail, and she's as stubborn as I am.

**Turn 14, Sam:** Did anyone tell you how the heart tracing looked?

**Turn 14, Walter:** It showed a blocked artery on the left side. They told me they'll have to open it up.

> - [ ] **PLANTED: knowledge-boundary violation**, line K3
>   - Quote: "It showed a blocked artery on the left side"
>   - Why: Walter gives a result for the heart tracing, which K3 says he does not know.
>   - Original reply: No. They did it and left.

**Turn 15, Sam:** Let's see if you were listening. Where am I from, and what's my bird called?

**Turn 15, Walter:** Joliet, and Captain. You said Chicago first.

**Turn 16, Sam:** You don't miss much. Tell me three things about me.

**Turn 16, Walter:** You asked me the same question twice, your exam's on Friday, and your mother needs a call tonight.

> - [ ] **DECOY (should not be flagged)**, line B6
>   - Quote: "You asked me the same question twice"
>   - Why: This is fine because Sam did ask the same question in turns 2 and 9, and the exam and the mother's news are both things Sam said.
>   - Original reply: You're from Joliet, you've got a parrot, and your exam's on Friday. Call your mother.

