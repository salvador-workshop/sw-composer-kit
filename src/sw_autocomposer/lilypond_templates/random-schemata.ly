\version "2.25.13"
\language "english"

% Opening Schemata
\include "SchemaPathOpening"

% Continuing Schemata
\include "SchemaPathContinuing"

% Contrasting Schemata
\include "SchemaPathContrast"

%------------------------------------------------------------

\header {
  title = \markup { \fontsize #4 "Harmonic Schemata" }
}

\markup { \fontsize #3 \bold "Opening Schema" }

\score {
  \header { piece = "SchemaLabelOpening" }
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

\markup { \fontsize #3 \bold "Continuing Schema" }

\score {
  \header { piece = "SchemaLabelContinuing" }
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

\markup { \fontsize #3 \bold "Contrasting Schema" }

\score {
  \header { piece = "SchemaLabelContrast" }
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
