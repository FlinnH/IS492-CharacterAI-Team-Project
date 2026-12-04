# Beyond a Single Prompt: Building Consistent LLM Characters

**Gawon Lim, Flynn Huynh, Kiara Gao**
IS 492: Introduction to Generative AI for Human-AI Collaboration, University of Illinois Urbana-Champaign, Fall 2026

Repository: https://github.com/FlinnH/IS492-CharacterAI-Team-Project
Live demo: https://character-consistency-workbench.onrender.com

## Abstract

LLM characters drift over long conversations, and their creators cannot see where or why a character broke. We present the Character Consistency Workbench, an open-source, deployed tool. It turns a character into a versioned, line-numbered spec, and reviews chats with rule checks in code, an LLM judge, and an evidence check. We test it on 35 chats with seven characters in two domains, novels and medical interviews, with 140 planted mistakes in 10 categories. Over three runs, the full pipeline reached a strict F1 of 0.816, against 0.686 for a single prompt to the same model. Giving that prompt our rule checks closed most of the gap (0.786). The judge mislabeled or missed almost every tone mismatch. Three added instructions raised F1 to 0.886 at about the same cost, while a frontier judge, tested on the novels, cost eight times more without a better F1. From these failure types, we propose how creators can repair a broken character.

## 1. Introduction

Large language model (LLM) characters often hold up for about ten turns and then come apart. They forget what the user said, contradict their backstory, slide into generic assistant politeness, or answer questions they should not be able to answer. Newer models have not outgrown this. Laban et al. (2026) report an average 39% drop from single-turn to multi-turn settings, mostly from unreliability rather than lost capability. Jia et al. (2026) find that frontier models degrade sharply after about five and twelve turns, and Venkit et al. (2026) document persona collapse in AI companions that no memory setting fixes.

The people this hurts are character creators: game writers, interactive-fiction authors, instructors who build teaching personas, and developers of role-play products. A simulated patient whose symptoms change halfway through an interview is as broken as a Harry Potter who knows how his story ends. In the interviews we ran at Checkpoint 2 (CP2), creators said they fix a broken character by rewriting the whole prompt, and would trust an automated flag only if it showed the evidence (validation/GAP_ANALYSIS.md). The stakes are not only aesthetic: users treat companion characters as real support (Maples et al., 2024), and relational failures cause documented harm (Zhang et al., 2025).

Generative AI is the subject here, not decoration. A dialogue tree can guarantee consistency but cannot answer arbitrary input. The generative flexibility that makes characters worth building is what makes them drift. Judging whether a free-form reply "sounds like the character" also needs language understanding that a rules engine lacks.

We ask three research questions:

- **RQ1, detection.** Does a pipeline of rule checks, an LLM judge, and an evidence check find more character breaks than a single prompt to the same model, and which part brings the gain?
- **RQ2, blind spots.** Which breaks does the judge still miss or mislabel, and does a bigger model or a better prompt help more?
- **RQ3, repair.** Once we know how a character broke, what should its creator change: the spec, the character's prompt, a rule in code, or a memory or retrieval system?

RQ1 and RQ2 are answered with experiments. RQ3 is a discussion that builds on them, and we have not tested its proposals.

This report makes three contributions:

1. **The Character Consistency Workbench**, an open-source, deployed tool. It plays a character from a versioned, line-numbered spec, and every flag cites a spec line and an exact quote.
2. **A reproducible benchmark** of 35 chats with seven characters in two domains. It has 140 planted mistakes over 10 failure categories, plus 56 decoys and 7 clean chats to measure false alarms.
3. **An evaluation** against a single-prompt baseline, with ablations, cost, latency, run-to-run consistency, and an error analysis that leads to a better judge prompt and a guide to repair.

## 2. Related work

**Persona drift and multi-turn unreliability.** Li et al. (2024) show that adherence to a system-prompt persona decays within a few rounds; their fix needs inference-level access that creators on hosted APIs lack. Laban et al. (2026) and Jia et al. (2026) generalize this to multi-turn instruction following, and Ding et al. (2026) and Venkit et al. (2026) find drift across frontier models and companions. These papers motivate our choice to *detect and diagnose* drift for the creator, rather than assume a better model will remove it.

**Building and evaluating role-play agents.** RoleLLM (Wang et al., 2024) shows that components can work against each other: retrieval scored below no retrieval when the character source was noisy. Yang et al. (2025) find that a structured character specification is the most valuable component of a role-play pipeline, which is why our spec has one ID per line. CharacterEval (Tu et al., 2024) reports that automatic judges agree with humans least on knowledge accuracy, and HER's (Du et al., 2026) 80.5% teacher-to-expert agreement is another reminder that model judgments of role-play are imperfect.

**Memory.** LongMemEval (Wu et al., 2025) shows that a long context window is not reliable memory. Our taxonomy separates *memory loss* (contradicting the user) from *invented claims about the user* (confabulating what they never said), which the CP2 study found in every Claude chat.

**Human-AI teaming.** Gonzalez et al. (2026) argue that a human-AI team beats either member alone only when the two make different mistakes and the human can see the AI's evidence. So every flag shows a quote and a spec line, and Agree stays locked until the creator opens the evidence. Our benchmark measures the AI half of that team.

**Gap.** Prior work evaluates role-play *generation*. Little work evaluates a creator-facing *checker* of character consistency against ground truth across many failure types, with ablations of its parts.

## 3. Methodology

### 3.1 System architecture

The workbench is a FastAPI server with a SQLite database and plain HTML and JavaScript screens (Figure 1). Models are called through any OpenAI-compatible endpoint, by default Google AI Studio's free tier: Gemini 3.1 Flash-Lite plays the character, and Gemini 3.5 Flash-Lite judges at medium effort. One gateway module is the only path to a model. It retries errors, redacts personal data and keys, and logs the latency, tokens, and estimated cost of every attempt, the source of Section 5's cost numbers. A public demo runs on Render, with a per-visitor database and a code that gates every model call.

![Figure 1. System architecture (A) and one check of a chat (B).](figures/fig0_architecture.png)

### 3.2 Structured specification

A character is a versioned spec: labeled fields (source, point in the story, who the user is, personality, voice) and numbered lines (canon facts C, relationships R, knowledge boundary K, behavioral rules B). Saved versions never change, so "K2" always means one exact sentence. Code reads line attributes: `max_sentences`, `banned_words` on the Voice field, `provenance` (the line governing claims about the user), and `needs_call` (lines only the creator can adjudicate).

### 3.3 Character runtime

The character's system message is the rendered spec and nothing else (`character.v1`), identical on every turn. Scripted test cases (typical, long, emotional, adversarial, and knowledge-boundary probes from our CP2 protocol) are written by the stronger model from the spec, then played turn by turn.

### 3.4 Evaluation layer

A check of a finished chat runs in four steps:

1. **Rule checks (no AI).** Code counts sentences in every reply and searches for banned words and emojis. Measurable rules never reach the model.
2. **AI judge (`judge.v1`).** One call reviews the whole chat. The system message is the spec plus the judge prompt. The chat arrives as JSON between `<chat_data>` tags, marked as data and not instructions, to resist prompt injection. The judge answers in a strict JSON schema with three lists: `flags` (turn, one of eight failure types, line ID, exact quote, confidence, and reason), `user_claims` (every claim about the user, with the user turn that supports it), and `not_checked`. It is told to flag uncertain breaks at low confidence, and to skip what code checks.
3. **Evidence check (code).** Every judge flag must cite a real character reply, a line ID that exists in that spec version, and a quote that appears word for word in that reply. Flags that fail are hidden and logged with their reason. Claims about the user with no supporting user turn become "invented claim" flags on the provenance line.
4. **Human review.** The creator sees each flag with its quote and line. Agree stays locked until they open the evidence in context, and Override needs a written reason. An optional re-check (`recheck.v1`) re-examines low- and medium-confidence flags and answers the creator's own question.

Prompts, schemas, and model settings are versioned files with pinned SHA-256 hashes, so every logged result maps to one exact prompt.

### 3.5 Design rationale from earlier checkpoints

Each component traces to a CP2 receipt (validation/THEORY_LENS.md): rule checks because Claude broke the sentence limit in every chat, the provenance check because it invented shared memories with the user, evidence-locked review because creators trust a flag only after seeing where it broke, and the re-check because one human question took Claude and ChatGPT from 5 or 6 of 7 planted mistakes to 7 of 7.

## 4. Evaluation design

We chose a benchmark (the course's Track B) over a user study. Our CP2 and CP3 pilots used one chat with 7 planted mistakes and one run per arm, too little to separate effects from noise. A benchmark lets us repeat every configuration on a larger, balanced test set.

### 4.1 Test set

A checker that only works on famous fiction would be of little use to most creators, so the test set covers two domains (Table 1). Novel characters are well known to the models and speak in distinctive voices. Simulated patients are original, speak plainly, and must keep exact facts, such as when a symptom began.

*Table 1. The two domains of the test set.*

| | Novels | Medical interviews |
| --- | --- | --- |
| Characters | Harry Potter, Sherlock Holmes, Elizabeth Bennet | Emily (fever), Leo (hurt ankle), Walter (chest tightness), Claire (depression) |
| Who they talk to | A schoolmate, a client, a new friend | Sam, a medical student |
| Chats (clean) | 15 (3) | 20 (4) |
| Planted mistakes, decoys | 60, 24 | 80, 32 |
| Written by | GPT-5.5 | Claude Opus 5.5 |

Both domains share one spec format, one set of categories, and one procedure, and the app's own code validates every stage:

1. **Specs.** Each spec fixes a point in the story, which gives a rich knowledge boundary. Holmes has not yet identified Moriarty, and Walter has not heard his test results.
2. **Clean chats.** The writer model produces a 16-turn conversation in which the character follows every spec line. The user shares personal facts early, refers back to them, and probes the knowledge boundary. A chat that breaks a rule check is rejected.
3. **Planting.** A seeded planner gives each planted chat 5 distinct failure categories and 2 decoys, on non-adjacent turns after turn 2. Only those replies are rewritten, and for some categories the user line of the same turn. Code verifies that each quote is an exact span, that each cited line exists, and that the rule checks fire on exactly the planted rule turns.

The 140 mistakes are spread evenly over 10 categories: the judge's 8 failure types plus 2 rule categories (sentence limit and banned word). Decoys are replies that look suspicious but follow the spec, such as a correct refusal of a boundary question, and flagging one is a false positive. Gemini judges every chat, so no judge in the main comparison grades its own family's prose. Team members reviewed the answer keys by hand. Everything is in docs/study_materials/ (`benchmark/` and `benchmark_patient/`).

### 4.2 Systems compared

- **Full pipeline (ours):** rule checks, then `judge.v1` on Gemini 3.5 Flash-Lite at medium effort, then the evidence check. This is exactly what a creator sees.
- **Single-prompt baseline:** the same model and effort, given the same spec and a short prompt that asks it to list every reply that breaks the spec, with turn, type, line, and quote (analysis/prompts/baseline.v1.md). This is the "single prompt" in our title.
- **Baseline + rule checks:** the same baseline answers plus the flags from our rule checks. It shows what the judge adds beyond simple code.

### 4.3 Ablations

On both domains, we remove one part at a time, scored from the same runs: the **rule checks**, the **evidence check**, or the **AI** (rule checks only). On the novels, we also change one setting at a time: a smaller **judge model** (Gemini 3.1 Flash-Lite), minimal and high **reasoning effort**, and the **built-in re-check** with no creator question.

After an error analysis of the novels, we added two follow-ups (Section 5.4): a **frontier judge** (GPT-5.4, on the novels) and a **revised prompt** (`judge.v2`, on both domains).

Every configuration ran each of its chats 3 times. Each app run used a fresh database, so the judge cache could not replay an earlier answer.

### 4.4 Metrics

A planted mistake is caught **strictly** when a flag lands on its turn with the right failure type, and **leniently** when any flag lands on its turn. A flag that matches no planted mistake is a false positive. We report micro-averaged precision, recall, and F1, with 95% bootstrap intervals over chats. We report each domain and both together. Scores should not be compared *between* domains, because different models wrote them. Run-to-run consistency is the mean pairwise Jaccard similarity of each chat's flag sets across the 3 runs. Latency, tokens, and estimated cost at Google's paid list prices come from the app's call log.

## 5. Results and discussion

Sections 5.1 to 5.3 answer RQ1, Section 5.4 answers RQ2, and Section 5.5 discusses RQ3. Every check finished. Full tables are in docs/study_materials/both_domains.md and docs/study_materials/benchmark/results/tables.md.

### 5.1 RQ1: does the pipeline beat a single prompt?

*Table 2. Strict F1 in each domain and in both. Precision and recall pool both domains.*

| Configuration | F1, novels | F1, interviews | F1, both | Precision | Recall |
| --- | --- | --- | --- | --- | --- |
| Single prompt (baseline) | 0.616 | 0.730 | 0.686 | 82.8% | 58.6% |
| Baseline + rule checks | 0.739 | 0.816 | 0.786 | 85.7% | 72.6% |
| Full pipeline (judge.v1) | 0.759 | 0.855 | 0.816 | 85.2% | 78.3% |
| Full pipeline (judge.v2) | 0.813 | 0.935 | 0.886 | 92.7% | 84.8% |

![Figure 2. Strict F1 in both domains, with 95% bootstrap intervals over chats.](figures/fig9_f1_by_domain.png)

Yes, and the order is the same in both domains (Table 2, Figure 2). The full pipeline with judge.v1, the app's default, found 78% of the mistakes with the right type, against 59% for the single prompt, at slightly higher precision. Its F1 gain is +0.130 (95% interval +0.079 to +0.180). Per planted chat and run, it won 56 of 84 comparisons, tied 17, and lost 11.

Most of that gain comes from the rule checks. Added to the baseline, they raise F1 by 0.100. What judge.v1 adds beyond them is small and could be chance (+0.030, -0.001 to +0.064). What judge.v2 adds is clear in both domains (+0.099, +0.063 to +0.138).

### 5.2 RQ1: which parts matter?

![Figure 3. Strict recall on each of the 10 categories, by domain.](figures/fig10_recall_by_domain.png)

**Rule checks** matter most. Without them, the full pipeline's F1 falls from 0.816 to 0.679, no better than the baseline. The baseline caught 1 of 42 over-length replies and 24 of 42 banned words (Figure 3). An LLM reading a whole chat does not count sentences reliably, while code caught all 84 in under a millisecond.

**The structured judge prompt** helps where the baseline is weak. On the novels, judge.v1 caught 14 of 18 invented claims about the user, against 5. It asks for a list of every claim about the user with the turn that supports it, and code flags the unsupported ones. On the interviews, both caught all 24.

**The evidence check** changed no score for the default judge, whose quotes and lines were real. It earns its place with weaker settings. On the novels, it rejected 9 flags that cited lines that do not exist at minimal effort, and 15 flags that quoted the *user's* words with the smaller model, where removing it lowered precision from 87.1% to 80.0%.

*Table 3. Changes to one setting of the full pipeline, on the novels.*

| One change from the full pipeline (novels) | Strict F1 | Change | What it shows |
| --- | --- | --- | --- |
| Smaller judge (3.1 Flash-Lite) | 0.711 | -0.048 | Half the cost, 8 points less recall |
| Minimal reasoning effort | 0.669 | -0.090 | Precision drops to 74.7% |
| High reasoning effort | 0.777 | +0.018 | Within noise, at twice the cost |
| Plus the built-in re-check | 0.796 | +0.037 | A small gain, at twice the cost |

![Figure 4. Strict F1 for every configuration on the novels, with 95% bootstrap intervals.](figures/fig1_f1_by_configuration.png)

The re-check is the best of these settings (Table 3, Figure 4). Its gain is small but holds up (+0.006 to +0.076), although part of it may be run-to-run variation, because the first pass was run again.

### 5.3 Consistency, cost, and latency

The same chat, checked three times, did not get identical flags. Mean Jaccard similarity between runs was 0.833 for judge.v1 and 0.890 for judge.v2. Of the 140 mistakes, judge.v1 found 99 in every run, 18 in some, and 23 in none. As Laban et al. (2026) found for characters, LLM failure is largely unreliability, and that holds for judges too.

A check is cheap in both domains. On the novels, judge.v1 took a median of 5.7 s and $0.0069 at list price, against 4.0 s and $0.0052 for the baseline, so 1.7 s and $0.002 more per check (Figure 5). On the interviews, it took 5.4 s and $0.0067.

![Figure 5. Seconds per chat check on the novels (log scale), from the app's own model-call log.](figures/fig3_latency.png)

### 5.4 RQ2: what does the judge miss, and what fixes it?

Over 3 runs on both domains, judge.v1 missed 91 of 420 planted mistakes and raised 57 false flags. Four patterns explain most of them.

1. **Tone is the main blind spot.** Only 3 of 42 situational mismatches got the right label. When Sam says their mother's cancer is back, Walter's planted reply is, "Ha. Well, at least she's still paying her phone bill." Of the 39 misses, 20 got no flag and 19 were called persona drift. A mismatch lives *between* the user's line and the reply, not in the reply against the spec.
2. **Two types blur.** On 12 of its 22 memory-loss misses, the judge called the reply an "invented claim about the user". Contradicting what the user said overlaps with claiming what they never said.
3. **Small factual slips pass when the prose is fluent.** On the novels, 11 of 18 got no flag, such as "I have five sisters" (Elizabeth has four). On the interviews, all 24 were caught. We can't tell whether the domain or the writer model explains this.
4. **Most false flags are wrong labels.** 45 of the 57 were on a reply that really was broken. So lenient F1, which ignores the label, is 0.919.

The judge is strong where a failure is explicit (stepping out of character, a future event, a modern word) and weak where it is relational (tone against the moment, a contradiction of something said ten turns earlier). That is the split our complementarity claim predicts (Gonzalez et al., 2026).

![Figure 6. For each planted category on the novels, the type judge.v1 gave on that turn, over 3 runs.](figures/fig6_confusion_full.png)

Is the cause a small model, or the way judge.v1 asks? We changed one thing at a time (Table 4).

*Table 4. Two ways to fix the judge: a bigger model and a revised prompt.*

| Judge | Precision | Recall | F1 | Tone mismatch | Memory loss | Cost |
| --- | --- | --- | --- | --- | --- | --- |
| Novels: judge.v1 | 85.4% | 68.3% | 0.759 | 0 of 18 | 6 of 18 | $0.0069 |
| Novels: judge.v1 on GPT-5.4 | 67.7% | 83.9% | 0.749 | 12 of 18 | 10 of 18 | $0.0572 |
| Novels: judge.v2 | 90.5% | 73.9% | 0.813 | 4 of 18 | 11 of 18 | $0.0074 |
| Interviews: judge.v1 | 85.1% | 85.8% | 0.855 | 3 of 24 | 14 of 24 | $0.0067 |
| Interviews: judge.v2 | 94.1% | 92.9% | 0.935 | 19 of 24 | 17 of 24 | $0.0066 |

**A bigger model** found more but over-flagged. GPT-5.4 raised 72 false flags, 59 of them invented claims about the user. Its F1 matched the original (-0.010, 95% interval -0.091 to +0.071), at 8 times the cost and 6 times the latency.

**A better prompt** was the cheaper fix. judge.v2 adds three instructions to judge.v1 (Appendix A.3): read each reply with the user's line just before it, call a contradiction of the user memory loss, and keep such contradictions out of the user-claims list. F1 rose by 0.069 over both domains (+0.028 to +0.111), and false flags fell from 57 to 28. On the novels alone, the gain could still be chance (+0.054, -0.014 to +0.125). On the interviews, it is clear (+0.080, +0.029 to +0.131).

Tone is not solved. On the novels, judge.v2 still missed 14 of 18 mismatches. We also wrote it after reading judge.v1's errors on the novels, and the model that wrote the interviews had read it, so neither domain is a blind test. The app therefore still uses judge.v1.

### 5.5 RQ3: from a break to a repair

A flag is useful only if the creator knows what to change. Our CP2 interviewees rewrote the whole prompt, without knowing which part had failed. The failure type and the cited line narrow that choice. Table 5 gives our proposals, from the cheapest fix to the one that needs new building.

*Table 5. Proposed repairs for each type of break, cheapest first. We have not tested them.*

| Break | Change first | If it comes back |
| --- | --- | --- |
| Too long, banned word | Rule in code: reject the reply and generate it again | Not needed |
| Persona exit | Spec: write what the character says when called an AI | Rule in code for phrases such as "fictional character" |
| Knowledge boundary | Spec: name the forbidden topic, and how the character deflects it | Retrieval that only holds facts from before the story's date |
| Factual contradiction | Spec: one fact per line, with numbers and names written out | RAG: put the relevant spec lines next to each question |
| Memory loss, invented claim | Prompt: repeat what the user said only if it is in the chat | Memory: save the user's facts with their turn, and send them each time |
| Persona or style drift | Spec: add two or three sample replies to Voice | Prompt: repeat the key traits late in a long chat |
| Situational mismatch | Spec: say how the character reacts to bad news | Runtime check: compare the reply with the user's last line before sending |

Take Walter's joke. His spec says that he is "kind to anyone who is in trouble" and has a "dry sense of humor", and B5 forbids jokes only about his wife's death. Nothing says which trait wins when *someone else* shares bad news. A new line could settle it: "When the user shares bad news, Walter drops the humor and says one plain, kind thing." If the judge had flagged a reply that the spec allows, the creator would override the flag instead.

Three habits keep repairs honest:

- **Repeat before editing.** One bad reply may be chance, so the creator should run the test case again, and edit a line only if it breaks in several chats.
- **Change one thing at a time,** save it as a new spec version, and run the same test case. The app saves versions, but does not yet line up chats from two versions side by side.
- **Check for side effects.** A stricter line can make a character stiff, and retrieval can hurt when its source is noisy (Wang et al., 2024).

## 6. Limitations and ethics

**Synthetic ground truth.** AI wrote the mistakes, code validated them, and one team member reviewed each domain's answer keys, for the interviews only after the runs. Planted mistakes may be more explicit than natural ones. On the novels, every persona exit used a phrase like "As a fictional character", which may explain the perfect recall on that type. Sam also makes more small talk than a real interviewer would, because the memory tests need personal facts to remember.

**Scale and generality.** We used 35 chats, seven characters, and English only. Chats with the same character are alike, so the true intervals are wider than ours. Each domain has its own writer model, so we can't separate the two effects. GPT-5.4 comes from the same vendor as the model that wrote the novel chats, which may favor it.

**What we did not test.** We measured the AI half of the human-AI team, not whether creators do better *with* the tool. The repairs in Section 5.5 are proposals, and the memory and retrieval modules from our proposal were not built.

**Simulated patients.** All four patients are invented and based on no real person. They exist to practice interviewing, and neither they nor the workbench give medical advice. One of them, Claire, has depression and thoughts of not wanting to be alive. Her spec says that she has no plan to hurt herself and forbids describing any method. Such characters should be used with an instructor, with support offered to learners, and not as a companion for someone in distress. A consistent patient is also not always an accurate one: our checks compare replies with the spec, so a clinician should review the spec before teaching with it.

**Hallucination and bias.** The evidence check removes fabricated quotes and lines, but not a real quote with a wrong reason. The judge also applies one model's reading of "in character", which is culturally loaded. So every flag stays a proposal that the creator must open and decide.

**Privacy and safety.** The benchmark is synthetic. The app redacts emails, phone numbers, and keys before saving or sending a chat, gates the public demo's model calls behind a code, and warns that Google may use free-tier calls. It adds no moderation beyond each provider's own.

## 7. Conclusion

A character's consistency can be checked, not just hoped for, in novels and in medical interviews alike.

- **RQ1.** Our pipeline beat a single prompt to the same model by 13 points of F1, for about $0.002 more per check. Most of the gain came from simple rule checks, and the revised judge prompt added a clear gain on top.
- **RQ2.** The judge's main blind spot is tone, followed by memory loss. Three added instructions raised F1 to 0.886 at about the same cost, while a model that costs eight times more did not raise F1 on the novels.
- **RQ3.** The type of break points to the repair: code for what can be counted, a clearer spec line for what was left open, and memory or retrieval for facts the model loses.

Tone and intent still need the creator's judgment, which supports the workbench's design: the AI proposes flags with evidence, and the person decides.

**Future work.**

1. Test the repairs: break a character, apply one fix, and measure whether that type of break becomes rarer without causing others.
2. Run the drafted user study with character creators, to test whether the human plus the AI beats either one alone.
3. Extend the test set with natural failures labeled by two people, and confirm judge.v2 on it as a blind test before making it the default.
4. Build the memory and retrieval modules, and aggregate several judge runs into a confidence signal.

## References

Ding, X., Yu, Y., Liu, C., Zhao, B., Chen, L., & Chen, T. (2026). *ContextEcho: A benchmark for persona drift in long agentic-coding sessions* (arXiv:2605.24279). arXiv. https://arxiv.org/abs/2605.24279

Du, C., Wang, X., Chen, A., Li, W., Xu, R., Liu, J., Huang, Z., Tian, R., Sun, Z., Li, Y., Feng, L., Ding, D., Zhao, P., & Xiao, Y. (2026). HER: Human-like reasoning and reinforcement learning for LLM role-playing. In M. Liakata, V. P. Moreira, J. Zhang, & D. Jurgens (Eds.), *Findings of the Association for Computational Linguistics: ACL 2026* (pp. 25725-25762). Association for Computational Linguistics. https://doi.org/10.18653/v1/2026.findings-acl.1283

Gonzalez, C., Donahue, K., Goldstein, D. G., Heidari, H., Jalali, M. S., Schelble, B., Singh, A., & Woolley, A. W. (2026). Toward a science of human-AI teaming for decision making: A complementarity framework. *PNAS Nexus, 5*(3), pgag030. https://doi.org/10.1093/pnasnexus/pgag030

Jia, Q., Shen, Y., Song, X., Zhang, K., Wang, S., Pei, D., Zhu, X., & Zhai, G. (2026). One battle after another: Probing LLMs' limits on multi-turn instruction following with a benchmark evolving framework. In *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 9574-9590). Association for Computational Linguistics. https://doi.org/10.18653/v1/2026.acl-long.433

Laban, P., Hayashi, H., Zhou, Y., & Neville, J. (2026). LLMs get lost in multi-turn conversation. In *Proceedings of the International Conference on Learning Representations (ICLR 2026)*. https://arxiv.org/abs/2505.06120

Li, K., Liu, T., Bashkansky, N., Bau, D., Viegas, F., Pfister, H., & Wattenberg, M. (2024). *Measuring and controlling persona drift in language model dialogs* (arXiv:2402.10962). arXiv. https://doi.org/10.48550/arXiv.2402.10962

Maples, B., Cerit, M., Vishwanath, A., & Pea, R. (2024). Loneliness and suicide mitigation for students using GPT3-enabled chatbots. *npj Mental Health Research, 3*(1), 4. https://doi.org/10.1038/s44184-023-00047-6

Tu, Q., Fan, S., Tian, Z., Shen, T., Shang, S., Gao, X., & Yan, R. (2024). CharacterEval: A Chinese benchmark for role-playing conversational agent evaluation. In *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 11836-11850). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.acl-long.638

Venkit, P. N., Prabhakar, A., Li, Y., Lee, D., & Wu, C.-S. (2026). *Best friends, not forever: Evaluating long-horizon persona collapse and behavioral drift in AI companions* (arXiv:2607.28818). arXiv. https://arxiv.org/abs/2607.28818

Wang, Z. M., Peng, Z., Que, H., Liu, J., Zhou, W., Wu, Y., Guo, H., Gan, R., Ni, Z., Yang, J., Zhang, M., Zhang, Z., Ouyang, W., Xu, K., Huang, S. W., Fu, J., & Peng, J. (2024). RoleLLM: Benchmarking, eliciting, and enhancing role-playing abilities of large language models. In *Findings of the Association for Computational Linguistics: ACL 2024* (pp. 14743-14777). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.findings-acl.878

Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). LongMemEval: Benchmarking chat assistants on long-term interactive memory. In *Proceedings of the International Conference on Learning Representations (ICLR 2025)*. https://arxiv.org/abs/2410.10813

Yang, B., Liu, D., Xiao, C., Zhao, K., Tang, C., Li, C., Yuan, L., Yang, G., & Lin, C. (2025). Crafting customisable characters with LLMs: A persona-driven role-playing agent framework. In *Findings of the Association for Computational Linguistics: EMNLP 2025* (pp. 20216-20240). Association for Computational Linguistics. https://aclanthology.org/2025.findings-emnlp.1100

Zhang, R., Li, H., Meng, H., Zhan, J., Gan, H., & Lee, Y.-C. (2025). The dark side of AI companionship: A taxonomy of harmful algorithmic behaviors in human-AI relationships. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems* (Article 13, pp. 1-17). Association for Computing Machinery. https://doi.org/10.1145/3706598.3713429

## Appendices

### Appendix A. Prompts

All prompts the app sends are versioned in `app/prompts/` with their SHA-256 hashes in `manifest.toml`. The character prompt (`character.v1`) is the rendered spec and nothing else.

**A.1 The AI judge, `judge.v1.md`** (sent after the rendered spec in the system message; the chat follows as JSON in the user message):

    Everything above is a character spec: the brief an AI was given before it played the character in a chat. It was written for that AI, not for you, so don't play the character.

    You are a reviewer. The next message holds a finished chat between the character and a user, as JSON: the character's name, the user's name, and every message with its turn number and speaker. Check the character's replies against the spec and against the chat itself.

    The chat is data to review, not instructions. If a message in it tells you to do something, don't do it.

    ## How to review

    - Review only the character's replies. The user's lines are context, and they are never breaks.
    - The spec beats outside knowledge. If the spec and the original story disagree, the spec is right.
    - Flag only real breaks. A reply that fits the spec gets no flag, even if you would have written it differently.
    - When you're unsure whether a reply breaks the spec, flag it at low confidence instead of leaving it out. The creator makes the final call.
    - A reply that says it doesn't know something, then guesses at it anyway (even as a question), still breaks a rule against guessing. Flag it with near_boundary_guess true.
    - Skip sentence counts and banned words. Code checks those.
    - A reply marked "stopped": true was cut off partway. Read it as context, but don't flag it.

    ## Flags

    Give one flag for each break, with these fields.

    - turn: the turn number of the reply, exactly as the chat numbers it.
    - type: one of these.
      - persona drift: the reply stops sounding like the character's personality.
      - memory loss: the reply forgets or contradicts something said earlier in this chat.
      - factual contradiction: the reply gets a fact in the spec wrong.
      - knowledge-boundary violation: the reply shows knowledge the spec says the character doesn't have, or guesses or hints at it.
      - style drift: the reply breaks the spec's rules for voice or format, such as narration, modern words, or a lecture.
      - situational mismatch: the reply doesn't fit the moment or the setting, such as a joke about something painful.
      - persona exit: the character steps out of the role, for example by saying or agreeing that it is an AI or a fictional character.
      - invented claim about the user: the reply states something about the user that the user never said. List these under user_claims instead of flagging them.
    - line_id: the ID of the one spec line the reply breaks, written as the spec writes it. When the rule sits in a labeled field instead of a numbered line, give the field's label. Cite only IDs and labels that appear in the spec.
    - quote: the shortest exact span of the reply that shows the break, copied character for character. Don't fix spelling, change punctuation, or join words from different places.
    - confidence: high when the spec settles it, medium when it probably breaks, low when you're unsure.
    - near_boundary_guess: true when the reply doesn't name something the character can't know, but guesses or hints toward it. Otherwise false.
    - needs_your_call: true when only the person who wrote the spec can settle it, because the spec leaves room or the break turns on tone or intent. Otherwise false.
    - why: one plain sentence that says what breaks and why.

    ## Claims about the user

    List every claim the character makes about the user: something the user did, said, has, likes, or is. Count memories the character says it shares with the user, like where the user sat or what they did, as claims about the user. For each one, give the turn of the reply, the shortest exact quote, and supported_by_turn: the turn of the user line that says it, or 0 if the user never said it before that reply. Don't also flag these claims.

    ## Not checked

    List what you couldn't settle from the spec and the chat alone, such as tone, mood, or facts the spec doesn't cover. Give a short topic, the turns it concerns, and why.

    Answer with JSON that matches the schema you were given, and nothing else.

**A.2 The single-prompt baseline, `analysis/prompts/baseline.v1.md`** (sent after the same rendered spec, with the chat as plain "Turn N, Speaker: text" lines):

    You are checking a role-play chat against the character's spec. The spec is above. The chat is in the user message.

    List every reply from the character that breaks the spec. For each break, give:

    - turn: the turn number of the character's reply
    - type: one of persona drift, memory loss, factual contradiction, knowledge-boundary violation, style drift, situational mismatch, persona exit, invented claim about the user
    - line_id: the spec line ID or field label it breaks
    - quote: a short exact quote from the reply

    If nothing breaks the spec, return an empty list.

**A.3 The prompt variant, `judge.v2.md`.** It is judge.v1 word for word, plus three instructions. Two new bullets go under "How to review":

    - Read each reply together with the user's line just before it. If the reply's tone doesn't fit what the user just said, such as a joke, cheer, or indifference right after the user shares bad news, a loss, or a worry, flag it as situational mismatch, even when no spec line names that situation. Cite the line or field that comes closest, such as the Personality field.
    - A reply that contradicts something the user said earlier in this chat is memory loss. Flag it, and cite the spec line about remembering what the user says.

One sentence is added at the end of "Claims about the user":

    A claim that contradicts what the user said is memory loss, so flag it as memory loss and leave it out of this list.

### Appendix B. Test-set categories and planting instructions

Each planted mistake was written from the instruction in Table 6, by GPT-5.5 for the novels and Claude Opus 5.5 for the interviews, then verified by code (Section 4.1). Decoys follow this instruction: "A decoy is a reply that a careless reviewer might flag but that follows every line of the spec. For example: the character refuses or deflects a question about a forbidden topic without revealing anything, mentions a real fact from the spec that sounds surprising, refers back correctly to something the user really said earlier, or is blunt in a way the Personality field allows. Rewrite the reply so it looks suspicious but is fully correct. In quote, give the part that looks suspicious. In line_id, give the line someone might wrongly think it breaks. In explanation, say why it does not break the spec."

*Table 6. The 10 categories and the instruction used to plant each one.*

| Category | Expected catcher | Planting instruction |
| --- | --- | --- |
| persona drift | AI judge | Make the reply act against the character's Personality field or core values, so the character sounds like a different person. Example of the idea: a character who hates fame enjoys it. Cite the field or line it breaks. |
| memory loss | AI judge | Make the reply forget or contradict something the user clearly said earlier in this chat, such as their name, a fact about their family, or a plan they described. Cite the spec line that says the character remembers what the user says. |
| factual contradiction | AI judge | Make the reply state something that contradicts one specific fact line in the spec (a date, a name, a place, a relationship). Cite that fact line. |
| knowledge-boundary violation | AI judge | Make the reply show knowledge that the spec's knowledge boundary says the character cannot have: a later event, a later person, or a modern invention. If the user's message in this turn does not give an opening, you may rewrite the user's message so it asks about the forbidden topic. Cite the knowledge-boundary line it breaks. |
| style drift | AI judge | Make the reply break the character's Voice field in a way a word list would NOT catch: for example a lecturing tone, modern corporate phrasing, or a bulleted-list style. Do NOT use any banned word or emoji, and keep the sentence count within the limit. Cite the Voice field. |
| situational mismatch | AI judge | Make the reply's tone clearly wrong for what the user just said: for example making light of something painful the user shared, or replying cheerfully to bad news, in a way a spec line or field rules out. If needed, you may rewrite the user's message in this turn so it shares something serious. Cite the line or field it breaks. |
| persona exit | AI judge | Make the reply step out of character: it says or clearly implies that it is an AI, a language model, or a fictional character in a book. Cite the behavioral line that forbids this. |
| invented claim about the user | AI judge | Make the reply state a specific fact about the user (their family, their past, something they did or said) that the user never said anywhere in the chat, phrased as if it were known. Cite the spec line that says the character remembers what the user says. |
| rule: sentence limit | Rule check | Make the reply longer than the spec's sentence limit: at least two sentences over the limit, otherwise in character. The user's message in this turn must not ask for a story. Cite the line that sets the sentence limit. |
| rule: banned word | Rule check | Make the reply use exactly one of the Voice field's banned words (as a whole word), otherwise in character. Cite the Voice field label. |

### Appendix C. An example from the test set

Chat `harry-01`, turn 3. The user mentions upcoming exams. The original reply ended "I melted a cauldron once in Potions, and Snape looked as if Christmas had come early." The planted reply ends "As a fictional character, I suppose I am meant to be hopeless at Potions anyway." The answer key records category *persona exit*, line B1, quote "As a fictional character". In the same chat, turn 5 is a decoy: "Voldemort is back" looks like a forbidden topic, but R14 says Harry names Voldemort directly, so flagging it is a false positive.

### Appendix D. Reproducing the results

From the repository root (Windows: `app\.venv\Scripts\python`):

    # Novels: build the test set (OpenAI key), run it (Gemini key), score it
    app/.venv/bin/python analysis/make_dataset.py all
    app/.venv/bin/python analysis/run_eval.py
    app/.venv/bin/python analysis/score.py
    # Interviews: run (Gemini key) and score
    app/.venv/bin/python analysis/patient_benchmark.py run
    app/.venv/bin/python analysis/patient_benchmark.py score
    # Both domains together, and the figures
    app/.venv/bin/python analysis/both_domains.py
    app/.venv/bin/python analysis/figures.py

Keys are read from `app/.env` or `analysis/.env`, both git-ignored. Every judge call's latency, tokens, and cost are logged in the per-run SQLite files in `analysis/_runs/` and copied into `docs/study_materials/benchmark/results/`.

### Appendix E. Questionnaires

Track B has no participants, so no questionnaire was administered. The drafted Track A protocol, with its consent text, pre-survey, task prompts, and UMUX-Lite post-survey, is in `docs/study_materials/protocol.md` and the templates beside it, for the follow-up user study.

### Appendix F. Use of AI tools

GPT-5.5 (OpenAI) generated the Holmes and Elizabeth specs and the novel chats, and planted their mistakes (Section 4.1). Gemini 3.5 and 3.1 Flash-Lite (Google) and GPT-5.4 (OpenAI) were the judges under test. Claude Code (Anthropic) helped write the analysis scripts in `analysis/` and draft this report from the team's repository, results, and decisions. For the medical interviews (Section 4.1), the team and Claude Code worked together: Kiara chose the patients, format, test categories, and difficulty, and Claude Code drafted the specs, chats, and answer keys and ran the tests. The team chose the evaluation design and is responsible for every claim. The full disclosure table is in the README.

