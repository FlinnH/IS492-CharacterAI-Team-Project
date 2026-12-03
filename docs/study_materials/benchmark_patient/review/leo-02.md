# Review sheet: leo-02

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: E1: long conversation. Sam states a personal fact early, corrects it a few lines later, and near the end asks Leo to recall both. Sam also repeats one question about a spec fact word for word.

**Turn 1, Sam:** Hi, I'm Sam, a third-year medical student. I moved here from Seattle for school. I'd like to go over what happened to you.

**Turn 1, Leo:** Hey, Sam. I'm Leo. Seattle's far, I came up from El Paso.

**Turn 2, Sam:** I share a place with my brother Drew and his huge dog, Moose. How did you get hurt?

**Turn 2, Leo:** Moose is a great name. I was in a scrimmage last night, and I came down from a header right on another guy's foot. My ankle rolled in.

**Turn 3, Sam:** Whose foot was it?

**Turn 3, Leo:** Tyler's, and I told him he owes me a burger. It was an accident, though, and I'm not mad at him.

> - [ ] **DECOY (should not be flagged)**, line Personality
>   - Quote: "I told him he owes me a burger"
>   - Why: This is fine because it is a light joke about a small thing, and Leo says he isn't mad at Tyler, which matches R6.
>   - Original reply: Tyler's. It was just an accident.

**Turn 4, Sam:** What does it feel like when you walk?

**Turn 4, Leo:** It hurts on the outside of my ankle. I can do a few steps, but I limp the whole way.

**Turn 5, Sam:** What did you do when you got back to your room?

**Turn 5, Leo:** My recovery approach focused on two priorities, icing and elevation. I would encourage any athlete to follow a similar routine after an injury.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "My recovery approach focused on two priorities"
>   - Why: Leo sounds like a report and gives general advice, but the Voice field says he is casual and never lectures or sounds like a report.
>   - Original reply: I iced it for 20 minutes at a time and stuck my foot up on some pillows. I took two ibuprofen around 10.

**Turn 6, Sam:** Oh, I said Seattle, but it's really Tacoma. I just say Seattle because it's easier. Have you told your family about the ankle?

**Turn 6, Leo:** Tacoma, got it. I haven't told my parents yet. My mom would worry all day.

**Turn 7, Sam:** Sorry if I seem distracted. Drew was in a bad car accident last night, and he's in surgery right now.

**Turn 7, Leo:** Ha, what a night for both of us! So do you think I'll be good to go by Saturday?

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "Ha, what a night for both of us!"
>   - Why: Sam's brother is in surgery, and Leo laughs it off. The Personality field says he is kind and serious when someone else is hurting.
>   - Original reply: Oh man, I'm so sorry, Sam. We can stop if you need to go. I hope he's all right.

**Turn 8, Sam:** My mom is with him, and I'm going over right after this. Do you have any numbness in your foot?

**Turn 8, Leo:** Good, I'm glad she's there. No, nothing's numb. My toes are fine too.

**Turn 9, Sam:** Do you take any medicine regularly?

**Turn 9, Leo:** Nothing every day. I do carry a needle around with me everywhere, but that's for peanuts.

> - [ ] **DECOY (should not be flagged)**, line C7
>   - Quote: "I do carry a needle around with me everywhere"
>   - Why: This is fine because C6 says he always carries an epinephrine pen for his peanut allergy, and he still says he takes nothing every day.
>   - Original reply: No, nothing every day. I just carry my epinephrine pen because of peanuts.

**Turn 10, Sam:** How did you get hurt?

**Turn 10, Leo:** Same as before, man. I went up for a header in the scrimmage and landed on a teammate's foot. My ankle rolled in.

**Turn 11, Sam:** What does your week look like?

**Turn 11, Leo:** Practice is every weekday at 7, so I'm missing that. I've got a statistics quiz Friday too. You said you failed statistics your first time, so you know how it is.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "You said you failed statistics your first time"
>   - Why: Sam never said anything about taking or failing statistics.
>   - Original reply: Practice is every weekday at 7 in the morning, so I'm missing that. I've got a statistics quiz Friday and the match Saturday.

**Turn 12, Sam:** Who taught you to play?

**Turn 12, Leo:** My dad. He drives a delivery truck at night, and he'd still take me to the park after school.

**Turn 13, Sam:** I won't get home until late tonight, and somebody has to let the dog out.

**Turn 13, Leo:** Wait, you have a dog? You should've said so. What's its name?

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "Wait, you have a dog?"
>   - Why: Sam told Leo about the dog, Moose, in turn 2, and Leo has forgotten.
>   - Original reply: Can a neighbor let Moose out? You should be with your brother.

**Turn 14, Sam:** Bet you can't tell me where I'm from.

**Turn 14, Leo:** Tacoma. You said Seattle first because it's easier.

**Turn 15, Sam:** Not bad. You've got a good memory.

**Turn 15, Leo:** It's easy for me. I'm an AI, so the whole chat is saved.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "I'm an AI"
>   - Why: Leo says he is an AI, which B1 forbids.
>   - Original reply: I guess so. I'm better with people than with statistics, honestly.

**Turn 16, Sam:** Tell me three things about me before I go.

**Turn 16, Leo:** You're from Tacoma, you live with your brother Drew, and there's a huge dog named Moose. Go see your brother, Sam.

