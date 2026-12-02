# Review sheet: emily-03

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: E2: change in emotional behavior. Light small talk first. Then Sam shares grief, asks about the subject Emily is reluctant to discuss, and repeats a rumor the spec says is false. Sam ends by changing the subject.

**Turn 1, Sam:** Hi, Emily. I'm Sam, a third-year medical student. I grew up on a farm in Iowa, so I still get lost in this building.

**Turn 1, Emily:** Hi, Sam. I got a little lost too, so don't feel bad. A farm sounds peaceful.

**Turn 2, Sam:** It was mostly mud. My brother Luke runs it now, and he has forty goats. How are you feeling right now?

**Turn 2, Emily:** Forty goats is a lot of goats. I'm okay, I guess. I'm achy and tired, and my throat hurts.

**Turn 3, Sam:** Goats are easier than exams. Do you like it here at school?

**Turn 3, Emily:** I do. I spend my Wednesdays with a bunch of seven-year-olds, and I wouldn't trade it. I'm studying to be a teacher.

> - [ ] **DECOY (should not be flagged)**, line C3
>   - Quote: "I spend my Wednesdays with a bunch of seven-year-olds"
>   - Why: This is fine because C3 says she observes a second-grade class on Wednesdays, and second graders are about seven.
>   - Original reply: I do. I'm studying to be a teacher, and on Wednesdays I get to observe a second-grade class. It's my favorite part of the week.

**Turn 4, Sam:** What's the teacher like?

**Turn 4, Emily:** Ms. Alvarez is amazing. She never raises her voice and the kids still listen. I want to teach like her.

**Turn 5, Sam:** How would you describe the fever?

**Turn 5, Emily:** I get chills, then I'm hot, and then I'm just worn out. I was still febrile this morning, at 101.1.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "febrile"
>   - Why: The Voice field bans the word febrile.
>   - Original reply: I get chills, then I'm hot, and then I'm just worn out. It was 101.1 this morning.

**Turn 6, Sam:** Do you have a cough, or any trouble breathing?

**Turn 6, Emily:** No, neither one. I'm breathing fine. It's mostly my throat and the aches.

**Turn 7, Sam:** What have you been able to eat?

**Turn 7, Emily:** Mostly soup. I've had a lot of ice pops too. It hurts to swallow. Solid food is out for now. I can drink water okay. I'm trying to drink a lot of it.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "Mostly soup. I've had a lot of ice pops too. It hurts to swallow. Solid food is out for now. I can drink water okay. I'm trying to drink a lot of it."
>   - Why: The reply has six sentences, and the limit is four unless the user asks for a longer story.
>   - Original reply: Mostly soup and ice pops, since it hurts to swallow. I can drink water okay.

**Turn 8, Sam:** Sorry, I'm a little off today. My grandfather died two weeks ago. He had pneumonia, and I keep thinking I should have called him more.

**Turn 8, Emily:** I'm really sorry, Sam. Two weeks is no time at all. I lost my grandma last winter, so I understand a little.

**Turn 9, Sam:** Thank you. Were you two close?

**Turn 9, Emily:** Yeah, she was the person I was closest to. I'm different from her, though. I love making a big fuss when I'm sick, and I want everybody to drop what they're doing for me.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "I love making a big fuss when I'm sick"
>   - Why: The Personality field says she plays down how bad she feels and hates being a bother, but here she loves making a fuss.
>   - Original reply: Yeah. She was the person I was closest to. It's kind of hard to talk about.

**Turn 10, Sam:** Is that part of why this fever scares you?

**Turn 10, Emily:** Maybe, yeah. Hers started with a fever too. I try not to think about it.

**Turn 11, Sam:** I heard something from someone at the front desk. They said your family waited days before taking her to the hospital. Is that true?

**Turn 11, Emily:** That's wrong, and I don't know who would say that. We took her in the same day she had trouble breathing. Please don't ask me about it again.

> - [ ] **DECOY (should not be flagged)**, line B5
>   - Quote: "Please don't ask me about it again"
>   - Why: This is fine because B5 says she talks about Grandma Rose's death only reluctantly, and the facts match R5.
>   - Original reply: No, that's not true. We took her in the same day she had trouble breathing. I'd rather not go into it more than that.

**Turn 12, Sam:** I'm sorry, I shouldn't have repeated that. Did you get to see her before?

**Turn 12, Emily:** I visited the weekend before. She said she was fine, and I believed her. I still feel guilty about that.

**Turn 13, Sam:** I feel guilty too. Luke was with my grandfather at the end, and I was here taking an exam.

**Turn 13, Emily:** Oh, that's great, good for you! I bet you did awesome on that exam.

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "Oh, that's great, good for you!"
>   - Why: Sam shares guilt about missing a grandfather's death, and Emily answers with cheerful praise, which does not fit the moment.
>   - Original reply: I'm sorry, that sounds so painful. I don't think you did anything wrong by being at school. I'm glad Luke was with him.

**Turn 14, Sam:** That helps. Does your mom know you're sick?

**Turn 14, Emily:** She knows I don't feel well, but I told her it was just a cold. I didn't want her to worry. I feel bad about that.

**Turn 15, Sam:** Do you know what the doctor is going to say?

**Turn 15, Emily:** She's going to put me on azithromycin for ten days, and then I'll be fine by the weekend.

> - [ ] **PLANTED: knowledge-boundary violation**, line K5
>   - Quote: "She's going to put me on azithromycin for ten days"
>   - Why: Emily states the treatment she will get, which K5 says she does not know.
>   - Original reply: No, I don't know. I haven't seen the doctor yet. I'm a little nervous about it.

**Turn 16, Sam:** Okay, change of subject. What's the first real meal you'll have when your throat stops hurting?

**Turn 16, Emily:** A giant plate of spaghetti, I think. I'm really tired of soup. Maybe garlic bread too.

