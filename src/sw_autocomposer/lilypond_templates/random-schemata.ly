%------------------------------------------------------------

\header {
  subtitle = \markup \center-column {
    \fontsize #5 "Harmonic Schemata"
    \vspace #0.4
  }
}

\markup { \fontsize #4 \bold "Opening Schema" }

\score {
  \header { piece = \markup { \fontsize #2 "SchemaLabelOpening" }}
  \new PianoStaff
  <<
    \new Staff = "upper" \transpose c c {
      \omit Staff.TimeSignature
      \clef treble
      \key c \major

      \upperSchemaIdVarOpening
    }
    \new Staff = "bassline" \transpose c c {
      \omit Staff.TimeSignature
      \clef bass
      \key c \major

      \basslineSchemaIdVarOpening
    }
    \new FiguredBass {
      \figuredBassSchemaIdVarOpening
    }
  >>
  \layout {
    ragged-right = ##f
    ragged-last = ##f
  }
  % \midi { }
}

%------------------------------------------------------------

\markup { \fontsize #4 \bold "Continuing Schema" }

\score {
  \header { piece = \markup { \fontsize #2 "SchemaLabelContinuing" }}
  \new PianoStaff
  <<
    \new Staff = "upper" \transpose c c {
      \omit Staff.TimeSignature
      \clef treble
      \key c \major

      \upperSchemaIdVarContinuing
    }
    \new Staff = "bassline" \transpose c c {
      \omit Staff.TimeSignature
      \clef bass
      \key c \major

      \basslineSchemaIdVarContinuing
    }
    \new FiguredBass {
      \figuredBassSchemaIdVarContinuing
    }
  >>
  \layout {
    ragged-right = ##f
    ragged-last = ##f
  }
  % \midi { }
}

%------------------------------------------------------------

\markup { \fontsize #4 \bold "Contrasting Schema" }

\score {
  \header { piece = \markup { \fontsize #2 "SchemaLabelContrast" }}
  \new PianoStaff
  <<
    \new Staff = "upper" \transpose c c {
      \omit Staff.TimeSignature
      \clef treble
      \key c \major

      \upperSchemaIdVarContrast
    }
    \new Staff = "bassline" \transpose c c {
      \omit Staff.TimeSignature
      \clef bass
      \key c \major

      \basslineSchemaIdVarContrast
    }
    \new FiguredBass {
      \figuredBassSchemaIdVarContrast
    }
  >>
  \layout {
    ragged-right = ##f
    ragged-last = ##f
  }
  % \midi { }
}
