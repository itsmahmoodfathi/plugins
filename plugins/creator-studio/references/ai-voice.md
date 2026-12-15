# Choosing an AI voice route

Compare on these, using current sources (search before recommending; this changes monthly):
| Question | Why it matters |
|----------|----------------|
| Does it speak the creator's dialect naturally? | Generic models flatten dialects. Test by ear. |
| Licence for commercial use (model weights and any parent model) | Some open models are non-commercial only. |
| Runs locally or in the cloud? | Local keeps the voice private; cloud is easier. |
| Cost to clone and to generate per minute | Free tiers often exclude cloning or commercial use. |
| Code-switching (mixing English terms) | Many creators mix languages. |
| Speed on the creator's computer | Minutes per finished minute of audio. |

Process that works:
1. Reference clip: 10 to 30 s of clean speech from the creator, plus its exact transcript.
2. Generate each sentence 2 or 3 times, keep the best take (a transcript check helps pick).
3. Join with 0.3 to 0.5 s pauses. Level to -14 LUFS, true peak at or under -1 dBTP.
4. Blind listen: hide one real line among the generated ones.
5. Disclose: platform AI label on every post.
