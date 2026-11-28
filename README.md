# sw-composer-kit

Salvador Workshop's toolkit for music composition and music studies.

## OVERVIEW

The goal of this project is to leverage LilyPond and other music-related libraries to create tools for music composition and study.

### Composition Prompts

This functionality is generates a set of composition prompts as a music composition exercise. Each "composition prompts" document contains a random set of:

- Harmonic Schemata
- Time Signature
- Eight-measure form
- Small form

![Composition prompts example](./docs/img/composition-prompts-example.png "Composition prompts example")

#### HARMONIC SCHEMATA

The harmonic schemata in these prompts are "stock musical phrases" that were part of a common musical language spoken in European conservatories around the time of Mozart's youth.

From Wikipedia:

> Galant Schemata, as described by Robert Gjerdingen in Music in the Galant Style, are "stock musical phrases" in Galant music (the style which was fashionable in the upper-class societies of Western Europe from the 1720s to the 1770s).   
Each schema has discernible internal characteristics—such as voice leading, number of events, and relative metric strength and weakness of such events—as well as normative placements in the musical structure as a whole. According to Gjerdingen, the usage of these schemata in a conventional, seamless sequence is "a hallmark of the galant style" and a consequence of the partimento pedagogical tradition of Neapolitan conservatories.

For more info, see:  

- [Wikipedia - Galant Schemata](https://en.wikipedia.org/wiki/Galant_Schemata)
- [Open Music Theory (v1)](https://openmusictheory.github.io/contents.html)
- [Open Music Theory (v2) - Counterpoint and Galant Schemas](https://viva.pressbooks.pub/openmusictheory/part/counterpoint/)

#### CLASSICAL FORMS & THEMES

Similarly, the musical forms in these prompts come from the European classical tradition, focusing on the _"sentence"_ and _"period"_.

**Sentences** have two subphrases: presentation + continuation. The presentation consists of the basic idea and repetition. Continuation has the same length as presentation. In addition, it typically has 4 key traits: fragmentation, more rhythmic activity, sequences, faster harmonic rhythm.

**Periods** have two subphrases (antecedent + consequent), each consisting of a basic idea and contrasting idea. The antecedent ends in a weaker cadence, while the consequent ends in a stronger cadence. In other words, the antecedent asks, and the consequent answers.

For more info, see:  

- [Wikipedia - Sentence (music)](https://en.wikipedia.org/wiki/Sentence_(music))
- [Wikipedia - Period (music)](https://en.wikipedia.org/wiki/Period_(music))
- [Open Music Theory (v1)](https://openmusictheory.github.io/contents.html)
- [Open Music Theory (v2) - Introduction to Harmony, Cadences, and Phrase Endings](https://viva.pressbooks.pub/openmusictheory/chapter/intro-to-harmony/)
- [Open Music Theory (v2) - The Phrase, Archetypes, and Unique Forms](https://viva.pressbooks.pub/openmusictheory/chapter/phrase-archetypes-unique-forms/)

## USAGE

### Requirements

- [Python >=3.13](https://www.python.org/downloads/)
- [Poetry](https://python-poetry.org/docs/)

### Scripts

Run these on a terminal in the project root.

#### `poetry install`

Sets up the project.

#### `poetry run generate-prompts`

Renders randomly-generated composition prompts (harmonic schemata, time signature, form) to a PDF and PNG images in the `output/` directory.

#### `poetry run generate-prompt-inventory`

Renders all possible prompts (harmonic schemata & forms) to PDFs and PNG images in the `output/` directory.
