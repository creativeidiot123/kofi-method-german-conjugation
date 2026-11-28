# Everyday German edition

A separate conversational edition, with 1112 contextual cloze cards covering 170 verb lemmas and reflexive constructions. The original full paradigm stays available as a reference.

- Core (645 cards): common verbs, multiple persons, common past and modal forms.
- Everyday (350 cards): useful additional vocabulary, present and perfect.
- Extra (117 cards): lower-priority or more specialized verbs, opt-in.
- Present and perfect favored; simple past especially for auxiliaries, modals and familiar narrative verbs. Common synthetic subjunctives and reusable würde constructions rather than drilling every rare synthetic form.
- Priority is a pedagogical approximation informed by subtitle lemma rankings, not exact measured card frequency. Film dialogue differs from real conversation; everyday needs such as bezahlen and wohnen are included. Examples use standard German, not phonetic slang.
- Sources: https://verbavia.com/blog/most-common-german-verbs/ ; https://grammis.ids-mannheim.de/systematische-grammatik/683 ; https://lernplattform.goethe.de/pluginfile.php/1496709/mod_folder/content/0/DTonlineA2_gesamt_K01-18_GR-RM_Rueckschau_DE.pdf
- The TSV contains all prompts and complete answers for review. Cloze structure and IDs were checked; linguistic/native-speaker and actual Anki import checks remain pending.
- New model and stable IDs do not overwrite or migrate the old deck. Optional Anki built-in German TTS requires an installed German voice; no bundled audio.

```sh
python build_everyday.py --check
pip install genanki
python build_everyday.py
python build_everyday.py --include-extra
```

Default export includes Core and Everyday only. Study Core first. Use --no-tts to disable playback.
