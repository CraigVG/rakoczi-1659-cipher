# George II Rákóczi to Charles X Gustav, camp before Sibiu, 30 December 1659

Rákóczi reports a defeat of Potocki’s Polish army and asks the Swedish king for military help by a previously mentioned route or through Silesia. The letter records what reached Rákóczi’s camp. The particular engagement remains unidentified.

**Read in part.** The reconstructed key reads 62 of 73 cipher words (84.9%) without an editorial repair or a conjectural value. The [English translation](translation_en.md) and [Latin reading](reading_la.md) distinguish the letter’s clear text, enciphered words and supplied letters. The [transcription](transcription.txt) follows the manuscript line by line. The [decryption](decryption.txt) shows what the [key](key_final.json) gives before any correction.

**Archived:** [doi:10.5281/zenodo.24960943](https://doi.org/10.5281/zenodo.24960943) (version 1.0.0; all versions: [doi:10.5281/zenodo.24960942](https://doi.org/10.5281/zenodo.24960942)).

## Historical setting

Rákóczi wrote during his siege of Sibiu, where his rival Ákos Barcsay held the town. In clear Latin he asks for at least six thousand troops. In cipher he describes a change of Cossack leadership. The surviving letters fit the replacement of Vyhovsky by the son of Khmelnytsky. Rákóczi says his envoy is waiting for a safer road. Three code words occur only once. The proposed identifications of the Cossacks (111), Muscovites (109) and Poles (106) depend on context. The opening of Khmelnytsky’s name (526) also remains open.

## Recovery and evidence

The 1644 Rákóczi *Clavis* failed to produce readable Latin. A ciphertext-only search fitted alternative assignments to 299 groups, using frequencies of five-letter sequences in Latin. The resulting key was fixed before testing it on six reserved passages. Of their 119 groups, 114 yielded scored letters, including *nouomotu*. None of 1,999 draws in each of four randomized comparisons matched the observed three-letter sequence score. The key was then refined across the whole passage. The reserved passages test the initial alphabet only.

An independent search excluded the clear Latin from scoring. Fifteen of 256 random starts reached the same highest-scoring assignment. It agreed with the first reconstruction on 65 of 75 two-digit symbols and independently recovered the reference to Potocki’s Polish army. Neither test determines the meanings of the single-use code words.

Five apparent clerk’s slips survive in the [mechanical output](decryption.txt). In manuscript order they give *concordei* for *concordes*, *iniurint* for *iniverint*, *iteer* for *iter*, *sublimen* for *sublimem* and *ala* for *alia*. The [collation](TRANSCRIPTION_DOUBTS.md) identifies the groups on the scan. The [word table](words.tsv) records each editorial decision.

## Sources and prior publication

Sándor Szilágyi printed this letter with the cipher in numbers in 1891. The edition differs from his transcription at three groups. Searches for the passage in Cyphersolver and Cryptiana found no earlier reading. Carl Wibling’s separate 1891 study, Edit Izsépy’s 1992 publication and the Swedish chancery registers remain unchecked for this passage. Priority remains open. Dan Bourdeau maintains Cyphersolver, which catalogues the letter as no. 4023. [Manuscript, catalogue and rights](SOURCES_AND_RIGHTS.md)

## Reproduce the edition

Run `python3 code/reproduce.py` from a fresh clone. It applies the key to all manuscript groups, compares every cipher and decryption line, and checks the word division and editorial count. It requires only the Python standard library.

## AI disclosure

Claude Fable 5.2 recovered the key and Latin reading. OpenAI Codex reviewed the reading, collated the transcription and independently recovered a key blind. Anthropic Claude coordinated the work. Craig Vander Galien directed the edition and takes responsibility for it.
