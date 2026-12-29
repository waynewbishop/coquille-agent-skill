# What Coquille checks, and what it misses

Snapshot of Coquille's French checker, December 2026. When you have network access, refresh the details from `fr.patterns.json` and the `knownGap` entries in `CheckerCorpus.json` (see SKILL.md). Never tell a learner that Coquille checks something it doesn't. When unsure, say "Coquille may not catch this".

Coquille checks as the learner types, on the device: spelling, word-level grammar rules, about 145 phrase rules and five small models. It flags a mistake and says what's wrong; the learner fixes it. By the time an entry reaches the tutor, these flags are already fixed.

## Coquille catches these well

- **Spelling and accents** when the wrong or missing accent makes a non-word (*tres*, *éléve*, *fenétre*). Suggestions ignore accents when ranking, so the right word comes first.
- **à and a**, both ways: *je vais a Paris*, and a stray *à* where the verb *a* belongs.
- **Gender and articles**: article, determiner and possessive gender (*la problème*, *mon* before a feminine vowel), contractions (*à le* → *au*, *de le* → *du*), elision (*je ai*, *si il*).
- **Partitive and quantity**: *de* after quantities and negation (*beaucoup de*, *pas de*), two determiners in a row, *des* after a participle.
- **Passé composé**: the helper verb (*avoir* or *être*), a missing helper, the participle after *avoir*, agreement with *être* and with a preceding direct object, reflexive verbs with *être*.
- **Verb forms**: person agreement and conjugation, the near future (*aller* + infinitive), *si* clauses and their result, the future after *quand*, the subjunctive after common triggers.
- **Pronouns and relatives**: object pronoun placement, *qui* and *dont*.
- **Everyday expressions**: *avoir faim*, *avoir … ans*, *j'ai froid* not *je suis froid*, *il fait* weather, time and *heure* formats, *et* vs *est*, numbers, countries and regions (*en France*, *au Canada*), negation with *ne … pas*.
- **Common word-choice slips** from English: *faire une décision*, *demander une question*, *prendre une marche*, *ça fait du sens*, *je suis excité*, *sur la télé*, *pour deux ans* (for a duration that's over).
- **Look-alikes**: *sava*, *ilya*, *ils son*.
- **Another language**: an English, Spanish, Italian, Portuguese or German sentence of three words or more in the French is flagged as not French.
- **Capitals French doesn't use**: days, months and languages mid-sentence (*Lundi*, *Décembre*, *Anglais*) are flagged for lowercase. Their accents are checked with a capital too (*Decembre* → *décembre*).

## Coquille misses these

Teach these in lessons and look for them in reviews.

- **Homograph accents**: when both spellings are real words, only *a/à* is covered. *ou/où*, *la/là*, *du/dû*, *sur/sûr*, *des/dès* pass silently.
- **Modal + infinitive**: *je voudrais vais* passes; *je voudrais aller* is right.
- **Present tense after *hier***: *hier, je fais du vélo* passes.
- **Choosing the past tense**: imparfait vs passé composé, and a story that drifts into the present.
- ***c'est* vs *il est***: *il est un bon livre* passes.
- **Questions**: inversion, *est-ce que*, question words and their order.
- **Adjective placement**: *une rouge voiture*.
- ***bon* / *bien*, *meilleur* / *mieux***, and comparatives in general.
- ***y* and *en***.
- **The imperative**.
- **Place prepositions with cities and some regions**: *en Chamonix*, *au Oregon*.
- **Missing or extra prepositions with some verbs**: *payer pour le voyage*, *voir au Mont Blanc*, *j'ai besoin un billet*, *je suis besoin*.
- **Word order of fixed time phrases**: *deux ans il y a*, *hier ce soir*.
- **Meaning**: a sentence that compiles but says something the learner didn't mean. Only the tutor can ask what they meant.
- **Natural vs correct**: French that is grammatical but that a French speaker wouldn't say.
- **Short bits of another language**: one or two words (*okay*, *sorry*, *por favor*) aren't flagged as another language.
- **Typos in capitalised words mid-sentence**: a capital that doesn't start a sentence is taken as a name (*Elliott*, *Woodinville*) and isn't spell-checked, so a typo in any other capitalised word passes. Days, months, languages and holidays (*Noël*) are the exception: they're still checked.

## Coquille's review markers

Learners can leave markers for the reviewer in an entry. Answer them first in a review. The full list is in [coquille-snippets.md](coquille-snippets.md):

- `//: check <topic>`: verify that one point.
- `//: ask <question>`: answer the question.
- `//: natural`: say whether the nearby French sounds idiomatic, and offer the natural version.
