# Cá bhfuil?

Run `python postional_main.py` from this folder. Python 3 builds an offline page in your user cache and opens it in your browser. Rerun after edits. The generated page includes the recordings, so keep it private if the clips are for personal use.

Start with the scratch on the door. Enter **ar aghaidh an dorais** or **Tá scríob ar aghaidh an dorais.** Press Enter to check and again to continue. Fadas matter. Capitalisation, extra spaces and final punctuation are ignored. Hint gives an English clue. Reveal shows the model answer. A wrong attempt or reveal costs the point. Switching modes or shuffling starts a new round.

Position asks for the missing words before the noun group. Noun form asks for the remainder including any missing article. Gender asks about the base noun. Audio clues can be partial or dialectal, particularly barr, bun, ar_chula and treasna.

Use **Practice set** to focus on one topic. Changing sets resets the score. In Counting in order, include the ordinal in Sentence and Position modes. For example, complete *Is í an liathróid dhearg* with *an tríú ceann ón tús*. In Noun form mode, type just *tús* for that picture.

## Play on a phone

Connect both devices to the same trusted home network. Run `python postional_main.py --phone` on your computer. Type the complete printed http link into your phone browser. If multiple links appear, try the next one if the first fails. Keep the computer awake and the terminal running while you open or reload the page. Press Ctrl+C to stop sharing. Each run creates a new link. Anyone who can reach the computer and knows the link can load the game and recordings. The server serves only the game page.

For a portable copy, run `python postional_main.py --export`. Transfer `IrishQuiz.html` to a device with a browser that runs local HTML files. File preview apps may disable interaction. Export again after edits. The generated copy contains the recordings.

## Add a question

Copy an object in `questions.json`, separating objects with commas. Save as UTF-8. Keep the starter notes as reference.

- Use an existing scene name for the same picture. To draw another scene add a branch in draw() in game.html before the unknown scene error.
- The model sentence joins start, phrase and ending with spaces. For example, split **Tá an liathróid | ar an | mbord** so that the noun exercise only asks for **mbord**.
- Set noun to the dictionary form, gender to masculine or feminine, english to the hint and why to a short grammar explanation.
- Optional audio is the filename without .mp3 under audio_files/positions. Omit it for silent cards.
- Optional `suffix` adds words after the noun, such as *idir an balla agus an teach*. Include them in Sentence answers. Position and Noun form display them outside the blank. Leave the suffix out of `also` entries.
- Optional topic groups cards in the practice selector. Cards without a topic appear in First pictures. Optional cue adds a short instruction beside the base noun.
- Optional also is an array of accepted alternative sentence completions, without the start. In Position mode alternatives must share the displayed ending. Noun form checks the model ending only.

The deck tests selected expressions from starter_examples/starter.txt. It uses fixed answers, so a valid translation outside the list can still receive a retry prompt.
