\version "2.25.13"
\language "english"

#(set-default-paper-size "letter")

\include "./random-schemata-vars.internal.ly"

\book {
  %% book paper, which is inherited by all children bookparts
  \paper {
    ragged-last-bottom = ##t
    %% Page footer: add a different part-tagline at part last page
    oddFooterMarkup = \markup {
      \column {
        \fill-line {
          %% Copyright header field only on book first page.
          \if \on-first-page \fromproperty #'header:copyright
        }
        \fill-line {
          %% Part tagline header field only on each part last page.
          \if \on-last-page-of-part \fromproperty #'header:parttagline
        }
        \fill-line {
          %% Tagline header field only on book last page.
          \if \on-last-page \fromproperty #'header:tagline
        }
      }
    }
  }

  %% book header, which is inherited by the first bookpart
  \header {
    title = \markup \center-column {
      \fontsize #3 "Composition Prompts"
      \vspace #0.5
    }
    % copyright = "Copyright line on book first page"
    parttagline = \markup { "Generated on " \generationDateTime }
    % tagline = \markup { "Generated on " \generationDateTime }
  }

  \bookpart {
    \include "./random-schemata.internal.ly"
  }

  \bookpart {
    \include "./random-forms.internal.ly"
  }

}