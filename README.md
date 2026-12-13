# Cá bhfuil?

Run `python postional_main.py` from this folder. Python 3 builds an offline page in your user cache and opens it in your browser. Rerun after edits. The generated page includes the recordings, so keep it private if the clips are for personal use.

Start with the scratch on the door. Enter **ar aghaidh an dorais** or **Tá scríob ar aghaidh an dorais.** Press Enter to check and again to continue. Fadas matter. Capitalisation, extra spaces and final punctuation are ignored. Hint gives an English clue. Reveal shows the model answer. A wrong attempt or reveal costs the point. Switching modes or shuffling starts a new round.

Position asks for the missing words before the noun group. Noun form asks for the remainder including any missing article. Gender asks about the base noun. Audio clues can be partial or dialectal, particularly barr, bun, ar_chula and treasna.

## Add a question

Copy an object in `questions.json`, separating objects with commas. Save as UTF-8. Keep the starter notes as reference.

- Use an existing scene name for the same picture. To draw another scene add a branch in draw() in game.html before the unknown scene error.
- The model sentence joins start, phrase and ending with spaces. For example, split **Tá an liathróid | ar an | mbord** so that the noun exercise only asks for **mbord**.
- Set noun to the dictionary form, gender to masculine or feminine, english to the hint and why to a short grammar explanation.
- Optional audio is the filename without .mp3 under audio_files/positions. Omit it for silent cards.
- Optional also is an array of accepted alternative sentence completions, without the start. In Position mode alternatives must share the displayed ending. Noun form checks the model ending only.

The deck tests selected expressions from starter_examples/starter.txt. It uses fixed answers, so a valid translation outside the list can still receive a retry prompt.
