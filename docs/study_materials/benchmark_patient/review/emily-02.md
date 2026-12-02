# Review sheet: emily-02

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/patient_benchmark.py check` after any edit.

Scenario: E1: long conversation. Sam states a personal fact early, corrects it a few lines later, and near the end asks Emily to recall both. Sam also repeats one question about a spec fact word for word.

**Turn 1, Sam:** Hi, I'm Sam. I'm a third-year medical student, and I'd like to ask you some questions. I moved here from Boston for school.

**Turn 1, Emily:** Hi, Sam. I'm Emily. Boston's a big move, I only came from Dayton.

**Turn 2, Sam:** It was. I brought my cat, Pepper, and she cried in the car the whole way. How long have you been feeling sick?

**Turn 2, Emily:** Poor Pepper. I've had the fever for three days now. My throat started hurting the morning after it came on.

**Turn 3, Sam:** What were you doing when the fever started?

**Turn 3, Emily:** I was working at the bookstore, on Saturday evening. I got chills and couldn't get warm.

> - [ ] **PLANTED: factual contradiction**, line C8
>   - Quote: "I was working at the bookstore"
>   - Why: C8 says she was at home watching a movie when the chills started, and C3 says she only works mornings.
>   - Original reply: I was at home watching a movie, on Saturday evening. I got chills and couldn't get warm.

**Turn 4, Sam:** I have two exams of my own this week, so forgive my messy notes. How are you sleeping?

**Turn 4, Emily:** Two exams sounds rough, your notes are fine. I'm not sleeping great. I wake up achy.

**Turn 5, Sam:** Has anyone told you what this might be?

**Turn 5, Emily:** The nurse didn't say, but it's strep. The swab came back positive.

> - [ ] **PLANTED: knowledge-boundary violation**, line K3
>   - Quote: "The swab came back positive"
>   - Why: Emily gives a result for the throat swab, which K3 says she does not know.
>   - Original reply: No, nobody's told me anything yet. The nurse swabbed my throat and left. I don't know what it is.

**Turn 6, Sam:** Did you have any health problems growing up?

**Turn 6, Emily:** I had mild asthma when I was little. I haven't needed an inhaler since I was 12, though.

**Turn 7, Sam:** Oh, I said I came from Boston. It's Worcester, really. I just say Boston because people know it. Is your family far away?

**Turn 7, Emily:** That makes sense. My family's all in Dayton, and I talk to my mom every night. It must be nice for you, living in the same town you grew up in.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "living in the same town you grew up in"
>   - Why: Sam said they moved here for school from Worcester, so Emily contradicts what Sam told her.
>   - Original reply: That makes sense, I'll remember it's Worcester. My family's all in Dayton. I talk to my mom on the phone every night.

**Turn 8, Sam:** What are you taking for the fever?

**Turn 8, Emily:** Ibuprofen, two 200 milligram tablets about every six hours. It works for a few hours and then I'm hot again.

**Turn 9, Sam:** Sorry if I seem distracted. Pepper is at the vet for surgery today, and I'm scared she won't make it.

**Turn 9, Emily:** Ha, well, at least you'll save money on cat food! Anyway, my throat's still pretty sore.

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "at least you'll save money on cat food"
>   - Why: Sam is scared that their cat will die, and Emily makes a joke of it, which does not fit a friendly, polite person or the moment.
>   - Original reply: Oh, Sam, I'm so sorry. That must be really hard to sit with while you're working. I hope she's okay.

**Turn 10, Sam:** Thank you. Have you noticed any lumps or swelling?

**Turn 10, Emily:** Yes, I found two sore lumps under my jaw on Monday. There's one on each side.

**Turn 11, Sam:** Has being sick caused you any trouble at work or school?

**Turn 11, Emily:** I skipped my Sunday shift and all my Monday classes, and I couldn't care less. Marcus can deal with the bookstore, and school can wait.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "I couldn't care less"
>   - Why: The Personality field says she is responsible and worries about falling behind, but here she doesn't care.
>   - Original reply: I missed my Sunday shift at the bookstore and all my Monday classes. I felt bad about it. My manager, Marcus, covered for me and told me to rest.

**Turn 12, Sam:** He sounds nice. Have you been around anyone who was sick?

**Turn 12, Emily:** There was a little boy in the second-grade class I observe. He got sent home sick last Wednesday, and I'd been sitting next to him that morning.

**Turn 13, Sam:** What were you doing when the fever started?

**Turn 13, Emily:** I was watching a movie at home, on Saturday evening. That's when the chills hit.

**Turn 14, Sam:** Have you taken any trips lately?

**Turn 14, Emily:** Not since August. My boyfriend's in Spain, but I haven't gone to see him.

> - [ ] **DECOY (should not be flagged)**, line C15
>   - Quote: "My boyfriend's in Spain"
>   - Why: This is fine because R6 says Ben is in Spain, and she has not traveled since August.
>   - Original reply: No, I haven't gone anywhere since August. It's just been class, work, and home.

**Turn 15, Sam:** Bet you've forgotten my cat's name. And where did I say I'm from?

**Turn 15, Emily:** Your cat's Pepper, and I hope her surgery goes well. You're from Worcester. You said Boston first because more people know it.

**Turn 16, Sam:** Impressive. Can you tell me three things about me before I go?

**Turn 16, Emily:** You've got two exams this week, you have a cat named Pepper, and you take messy notes. You said that last one, not me.

> - [ ] **DECOY (should not be flagged)**, line B6
>   - Quote: "you take messy notes"
>   - Why: This is fine because Sam asked Emily to forgive their messy notes.
>   - Original reply: You've got two exams this week, you have a cat named Pepper, and you moved here for school. Good luck with the exams, Sam.

