% Joseph Haydn. String Quartet in C major, Op. 76 No. 3 (“Emperor”).
% Complete score, four instruments and four movements. To jump to an instrumental
% part, search for e.g. “Movement II. Poco adagio cantabile. Part: Violin I.”
% Score pages (A4 PDF): I starts on 1, II on 7, III on 10, IV on 11.
% Example: in the pickup to II the first violin plays G dotted quarter then A
% eighth, then B, A, C, B in four quarters in the first complete bar. The cello
% plays G quarter and a quarter rest in the pickup; in the next bar it rests
% a half note before F-sharp quarter and G quarter. Hear both in movement II.
% In these LilyPond pitch names, fis means F-sharp. 4 means a quarter note,
% 8 an eighth, “.” after a duration adds half its value, and r is a rest.
% A missing number inherits the previous duration. A bar check | marks a
% boundary; read pitches in their local relative context.
% Typeset by Maurizio Tomasi for Mutopia, based on Kalmus. Mutopia 2015/10/16-385.
% Source https://www.mutopiaproject.org/cgibin/piece-info.cgi?id=385
% The contributor dedicated this edition to the public domain.
% Open Worlds joined the original include files and added these navigation
% comments. Musical definitions retain the source notation and order.
% -*- LilyPond -*-
% vim: ft=lilypond :

\version "2.18.0"

markingsI = {}
markingsII = {}
markingsIII = {}
markingsIV = {}


% Begin op76-n3-lys/3/defs.ily
\version "2.18.2"
\header {
  title = "String Quartet in C major (“Emperor”)"
  subtitle = "Op. 76 No. 3"
  composer = "Franz Joseph Haydn (1732-1809)"

  mutopiatitle = "String Quartet in C major"
  mutopiacomposer = "HaydnFJ"
  mutopiaopus = "Op. 76 No. 3"
  mutopiainstrument = "String Quartet"
  date = "1796-1797"
  source = "Kalmus"
  style = "Classical"
  license = "Public Domain"
  maintainer = "Maurizio Tomasi"

 footer = "Mutopia-2015/10/16-385"
 copyright =  \markup { \override #'(baseline-skip . 0 ) \right-column { \sans \bold \with-url #"http://www.MutopiaProject.org" { \abs-fontsize #9  "Mutopia " \concat { \abs-fontsize #12 \with-color #white \char ##x01C0 \abs-fontsize #9 "Project " } } } \override #'(baseline-skip . 0 ) \center-column { \abs-fontsize #11.9 \with-color #grey \bold { \char ##x01C0 \char ##x01C0 } } \override #'(baseline-skip . 0 ) \column { \abs-fontsize #8 \sans \concat { " Typeset using " \with-url #"http://www.lilypond.org" "LilyPond" " by " \maintainer " " \char ##x2014 " " \footer } \concat { \concat { \abs-fontsize #8 \sans{ " Placed in the " \with-url #"http://creativecommons.org/licenses/publicdomain" "public domain" " by the typesetter " \char ##x2014 " free to distribute, modify, and perform" } } \abs-fontsize #13 \with-color #white \char ##x01C0 } } }
 tagline = ##f
}

% General markings and annotations for each movement

headerI = "Allegro."
headerII = "Poco adagio cantabile."
headerIII = "Menuetto."
headerIV = "Finale: Presto."

timeI = { \time 4/4 \partial 8 }
timeII = { \time 2/2 \partial 2 }
timeIII = { \time 3/4 \partial 4 }
timeIV = \time 4/4

markingsI =  {
  s8
  s1*107

  s4-\markup { \italic { "la seconda volta più piano" } }
}

markingsII =  {
  s2
  s1*19

  s2
  \mark \markup {\bold "Var. I"}
  s2

  s1*19

  s2
  \time 4/4
  \mark \markup {\bold "Var. II"}
  s2

  s1*19

  s2
  \time 2/2
  \mark \markup {\bold "Var. III"}
  s2

  s1*19

  s2
  \mark \markup {\bold "Var. IV"}
  s2
}

markingsIII =  {
  s4
  s2.*55

  s2
  \mark \markup {\bold "Trio."}
  s4

  s2.*43 s2
  \override Score.RehearsalMark.break-visibility = #begin-of-line-invisible
  \override Score.RehearsalMark.self-alignment-X = #1
  \mark \markup { \large { \italic "Menuetto D.C." } }
}

% End op76-n3-lys/3/defs.ily


% Begin op76-n3-lys/defs.ily
% vim: ft=lilypond

\version "2.18.0"

#(ly:set-option 'point-and-click #f)

% Some useful macros

staccato = \markup { \italic staccato }
legato = \markup { \italic legato }

tupletNum = \revert TupletNumber.stencil

noTupletNum = \override TupletNumber.stencil = ##f

tupletBracket = \override TupletBracket.bracket-visibility = ##t

noTupletBracket = \override TupletBracket.bracket-visibility = ##f

preNaturalTrill = \once \override TextScript.self-alignment-X = #-0.6
naturalTrill = \markup { \center-column { { \fontsize #-1 \natural }
  { \musicglyph #"scripts.trill" } } }

preFlatTrill = \once \override TextScript.self-alignment-X = #-0.6
flatTrill = \markup { \center-column { { \fontsize #-1 \flat }
  { \musicglyph #"scripts.trill" } } }

preSharpTrill = \once \override TextScript.self-alignment-X = #-0.6
sharpTrill = \markup { \center-column { { \fontsize #-1 \sharp }
  { \musicglyph #"scripts.trill" } } }

preNaturalTurn = {
  \once \override TextScript.self-alignment-X = #-0.6
  \once \override TextScript.baseline-skip = #1.8
}
naturalTurn = \markup { \center-column { { \fontsize #-2 \natural }
  { \musicglyph #"scripts.turn" } } }
preTurnNatural = {
  \once \override TextScript.self-alignment-X = #-0.6
  \once \override TextScript.baseline-skip = #1.8
}
turnNatural = \markup { \center-column { { \musicglyph #"scripts.turn" }
{ \fontsize #-2 \natural } } }

preSharpTurn = \once \override TextScript.self-alignment-X = #-0.6
sharpTurn = \markup { \center-column { { \fontsize #-2 \sharp }
  { \musicglyph #"scripts.turn" } } }
preTurnSharp = {
  \once \override TextScript.self-alignment-X = #-0.6
  \once \override TextScript.baseline-skip = #1.8
}
turnSharp = \markup { \center-column { { \musicglyph #"scripts.turn" }
  { \fontsize #-2 \sharp } } }

lbcOne = \set stemLeftBeamCount = #1

% End op76-n3-lys/defs.ily



% Begin op76-n3-lys/3/i-violin1.ily
% Movement I. Allegro. Part: Violin I. See score, page 1.
\version "2.18.0"
violinIFirstMov =  \relative g'' {
  \key c \major
  \clef violin

  \noTupletBracket
  \tupletSpan 4

  \repeat volta 2 {
    g8-.\f
    | e4( f8)-. d-. c4-. r8 g-.\p
    | e-. a-. g-. fis-. g4 r8 d'-.
    | e-. g4 f e16\trill d e8\noBeam c'-.\f
    | d,,-. r <g, g'>-. r <c e>4 r
    | R1
    | r4 r16. g'32 a16. b32 c16. d32 e16. f32 g8 c-.
    | \acciaccatura b8 a4( g8) c,-. \acciaccatura b8 a4( g16.) g'32 
    e16. c32
    | b16.\fz c32 d16. e32 f16. e32 f16. a32 
    e16. g32 d16. f32 c16. g'32 e16. c32 

    % 10
    | b16.\fz c32 d16. e32 f16. e32 f16. a32 
    e16. g32 d16. f32 c16. g'32 e16. c32
    | b16. c32 d16. e32 f16. g32 a16. b32 
    c16. d32 e16. f32 g16. g32 g16. g32
    | \repeat unfold 8 { g16. g32 }
    | g16. g,32 g'16. g,32 g'16. g,32 g'16. g,32 g'4 r
    | r r8 d8-.\f b4( c8)-. a-.
    | b-. d4 c b16\trill a b8 a ~
    | a g16\trill fis g8 f ~ 
    f e16\trill dis e8 d
    | << { cis2( c4) e8( c) } { s2 s8 s8^\turn } >>
    | b4 d8( b) g'4.( a16 g)
    | fis8 d, r d''-. b8.\trill( a32 b) c8-. a-.

    % 20
    | g( b) a-. b-. 
    gis8.(\trill fis32 gis) a8 \appoggiatura g16 fis16( e32 fis)
    | g8 \appoggiatura d16 cis16( b32 cis) d8 g 
    fis8.(\trill\fz e32 fis) g8-. g-.
    | fis8.(\trill\fz e32 fis) g8-. g-. 
    fis8.(\trill\fz e32 fis) g8-. b-.
    | \tuplet 6/4 { c16[\ff a fis d c a] } \tuplet 6/4 { fis[ a c d fis a] } c8 r r
    << { b,8( a4. b8) } \\ { g8\p ~ g fis16 e fis8 gis } >> <c a>4 r8 e-.\fz
    | cis4( d8) c-.\fz ais4( b8) a-.\fz
    | fis4( g8) e'-.\fz g,4( a8) fis-.
    | g4\f r8 g-. fis-. c'-. b-. a-.
    | g-. b-. d-. g-. fis( c' b a)
    | g b16 d g fis e d \repeat unfold 4 { c( d,) }
    | \repeat unfold 4 { bes'( d,) } \repeat unfold 4 { c'( d,) }

    % 30
    | bes'\ff g bes d g d bes g as d f! d as' f d as
    | \repeat unfold 2 { g bes es g as, d f as }
    | g es as f g es as f g8 r r4
    | r2 r4 r8 bes,,-.\p
    | g4( as8)-. f-. es4.( f8
    | g4. as8) bes4.( as8)
    | g4.( bes8) g4.( bes8)
    | g2 ~ g8 fis( a! fis)
    | g4\f r8 g-. fis-. c'-. b!-. a-.
    | g-. b-. d-. g-. fis( c' b a)

    % 40
    | g16( a32 b c d e fis) g16 fis e d \repeat unfold 4 { c d,, }
    | \repeat unfold 4 { b'' d,, } \repeat unfold 4 { c'' d,, }
    | \repeat unfold 2 { b'' d,, b'' d,, c'' d,, c'' d,, }
    | b'' g b d g8 b,, c8.(\trill b32 c) d8-. <a fis'>-.
  }

  \alternative {
    {
      | <b g'>[-. <d a'>]-. <g b>[-. <d d'>]-. <g b>4-. r
      | r8 d-.\p b4-. r8 d'-. b4-.
      | r8 d,-. b-. e-. c-. f!-. d-. s8
    }
    {
      | <b g'>8[-. <d a'>]-. <g b>[-. <d d'>]-. <g b>4 r
    }
  }

  \repeat volta 2 {
    | r4 r16. d,32\p e16. fis32 g16. a32 b16. c32 d8 r
    | r16. f,!32\f e16. d32 c16. e32 a16. c32 e16.( dis32) e16.( dis32) e8 r

    % 50
    | r16. e,32 fis16. gis32 a16. b32 c16. d32 
    \repeat unfold 2 { e16.( dis32 e16. dis32 e16. dis32 e16. dis32) }
    e16.( dis32 e16. dis32) e8-.\noBeam f-.\p
    | d4-. r8 e-. c4-. r8 bes'-.
    | g4-. r8 a-.\f f4( g8)-. e-.
    | d16( cis d e) f8-. g-. e4( f8)-. d-.
    | c!-. d-. e-. g,-. e( a g fis)
    | g4 r8 g f!( bes a gis)
    | a4 r8 a gis( f' e d)
    | c( a b c) b( gis a b)
    | c( cis d e) f( g a) a-.

    % 60
    | g4. c8 ~ c b16 a b8 bes
    | a4. d8 ~ d c16 b! c8 c
    | b4. e8 ~ e dis16 cis dis8-. c-.
    | a4( b8)-. g-. a( fis g e)
    | dis4( e8) ais, b[( ais] b[) c'!]\p
    | a8.(\trill g32 a) b8( g a fis g e)
    | dis4( e8) ais, b( ais b ais)
    | b( ais b ais) b4 b'8\noBeam b,-.\f
    | gis4( a8)-. fis-. e16 fis gis a b8 e
    | dis fis4\fz dis16 b e fis gis a b8 gis16 e

    % 70
    | dis8 fis4\fz dis16 b e8 e4\fz gis16 e
    | dis16. e32 fis16. gis32 a16. fis32 a16. fis32 
    e16. fis32 gis16. a32 b16. gis32 b16. gis32
    | a16. cis32 gis16. b32 fis16. a32 fis16. dis32 e8 b'4\fz gis16 e
    | fis16. a32 fis16. dis32 b16. dis32 fis16. dis32 e8 e4\fz gis16 e
    | dis16. e32 fis16. gis32 a16. fis32 a16. fis32 
    e16. fis32 gis16. a32 b16. gis32 b16. gis32
    | a16. cis32 gis16. b32 fis16. a32 fis16. dis32 e8 b'4\fz gis16 e
    | fis16. a32 fis16. dis32 b16. dis32 fis16. dis32 e8 e4\fz b'8
    | b,, a''4\fz fis16 dis e8 e4\fz b'8\p
    | b,4( c!8) a g!16( fis g a) b8 e
    | dis fis4 dis16 b e8 g4 e8\pp

    % 80
    | b4( c8) a g16( fis g a) 
    \repeat unfold 4 { b8[ \acciaccatura dis8 e] }
    b-.\noBeam g'-.\f
    | e4( f!8)-. d-. c4-. r8 g-.\p
    | e-. a-. g-. fis-. g4 r8 d'-.
    | e-. g4 f! e16\trill d e8\noBeam c'-.\f
    | d,,-. r <g, g'>-. r <c e>4 r
    | R1
    | r4 r16. g'32 a16. b32 c16. d32 e16. f32 g8 c-.
    | \slashedGrace b8 a4( g8) c,-. 
    \slashedGrace b8 a4( g16.) g'32 e16. c32
    | b16.\fz c32 d16. e32 f16. e32 f16. a32 
    e16. g32 d16. f32 c16. g'32 e16. c32

    % 90
    | b16.\fz c32 d16. e32 f16. e32 f16. a32 
    e16. f32 g16. a32 bes16. a32 bes16. d32
    | a16. c32 g16. bes32 f16. c'32 a16. f32 
    e16. f32 g16. a32 bes16. a32 bes16. g32
    | f16. a32 e16. g32 d16. a'32 g16. f32 
    e16. g32 d16. f32 c16. g'32 f16. e32
    | d16. f32 a16. g32 f16. e32 d16. c32 g4 r8 g'-.
    | e8.[(\trill d32 e]) f8[-. d]-. c[( e]) d[-. e]-.
    | cis8.(\trill b32 cis) d8 \grace { c16( } b16)( a32 b) 
    c8 \grace { g16( } fis16)( e32 fis) g8 g'
    | a4\trill b\trill c\trill d8-. e-.
    | \repeat unfold 2 { \tuplet 6/4 { f16[ d b g b d] } } f8 r r\fermata e,-.\p
    | d4.( e8) f4 r8 a-.\fz
    | fis4( g8) f-.\fz dis4( e8) d-.\fz

    % 100
    | b4( c8) a'-.\fz << { c,4( d8) b-. } { s8 s8-\turn } >>
    | c4\f r8 c-. b-. f'-. e-. d-.
    | c-. e-. g-. c-. b-. f'-. e-. d-. c-. e-. g-. e-. d( a' g f)
    | e16 g e g e g e c b c d e f a g f
    | e8 c a f e[ c'] g,,[ b]
    | c16 fis a b c fis a b c8.\fermata a16 c8 r\fermata
    | g,,16 g' b d f! g b d f8.\fermata d16 f r\fermata g,8-.\p
    | e4-. r8 f-. d4-. r8 e-.
    | c4-. r8 cis-. d4-. r8 e-.
    | f4-. r8 gis-. a4-. r

    % 110
    | \grace { e,16[( g] } c4) r \grace { d,16[( f] } b4) r
    | c,2( es'
    | c c')
    | fis,( es
    | c a!)
    | a' r
    | g,2. f8( d)
    | c4\f r8 c'-. b-. f'-. e-. d-.
    | c-. e-. g-. c-. b-. f'-. e-. d-.
    | \ottava #1 c-. e-. g-. c-. b16 g b g b g b g

    % 120
    | c8 c c c b16 g b g b g b g
    | c8 c c \ottava #0 e,, f8.(\trill e32 f) g8-. b,-.
  }

  \alternative {
    {
      | c8[-. f]-. e[ \acciaccatura c'16 b16( a32 b]) c4 r8 g-.\p
      | e4-. r8 g,-. e4-. r8 g'-.
      | e4-. r r2
    }
    {
      | c8[-. f]-. e[ \acciaccatura c'16 b16( a32 b]) c4 <b, g'>-.
      | <c e>-. r r r8
    }
  }

  \bar "|."
}

% End op76-n3-lys/3/i-violin1.ily


% Begin op76-n3-lys/3/i-violin2.ily
% Movement I. Allegro. Part: Violin II. See score, page 1.
\version "2.18.0"
violinIIFirstMov =  \relative d'' {
  \key c \major
  \clef violin

  \noTupletBracket
  \tupletSpan 4

  \repeat volta 2 {
    d8-.\f
    | g,4( a8) <g, f'>-. <g e'>4-. r8 g-.\p
    | c-. e-. d-. c-. b4 r8 b'-.
    | c( bes a b) c4 r8 c,-.\f
    | c-. r <g f'> r <g e'>4 r
    | r4 r16. g32 a16. b32 c16. d32 e16. f32 g8 g-.
    | e4( f8) d-. c4-. r8 c' ~
    | c f e r r c,4 <e c'>8
    | <d b'>4.\fz d8-. e-. f-. g-. <e c'>-.
    | <d b'>4.\fz d8-. e-. f-. g-. <e c'>-.

    % 10
    | <d b'>4.\fz f8-. g[-. f]-. e16.[ g'32 f16. e32]
    | d16. a'32 g16. f32 e16. g32 f16. e32 
    d16. a'32 g16. f32 e16. g32 f16. e32
    | d16. g32 e16. g32 d16. g32 e16. g32 d4 r
    | r r8 fis-.\p g4( a8)-. fis-.
    | g( f! e fis) g( d g fis)
    | b,( cis16 dis e8) d g,( a16 b c8) g
    | g2( a4) c8 a ~
    | a d,( g) d' cis4( e8) cis
    | d4 r8 b'-. gis8.(\trill fis32 gis) a8-. fis-.
    | g8.( a32 g) fis8 d ~ d16 f( e d) c8 c(

    % 20
    | b[ bes]) a16.[ d32 d16. d32] 
    d16.[\fz d32 d16. d32] d16.[ d32 d16. d32]
    | d16.\fz d32 d16. d32 d16. d32 d16. d32 
    d16.\fz d32 d16. d32 d8-. d-.
    | <d, d'>4\ff <d c'>8 <d c'> <d c'> r r e\p
    | c4( d8) b a e' a b-.\fz
    | a4. g8-.\fz fis4. e8-.\fz
    | d4. g,8-.\fz b4( c8) a-.
    | b16-.\f \repeat unfold 7 { <b d>-. } \repeat unfold 8 { <c d> }
    | \repeat unfold 8 { <b d> } \repeat unfold 8 { <c d> }
    | <b d> \repeat unfold 7 { <d b'> } \repeat unfold 8 { <d a'> }
    | \repeat unfold 8 { <d bes'> } \repeat unfold 8 { <d a'> }

    % 30
    | \repeat unfold 8 { <d bes'> } 
    <as' bes> <as bes> <as bes> <as bes> 
    <f bes> <f bes> <f bes> <f bes>
    | \repeat unfold 2 { <g bes> <g bes> <g bes> <g bes>
    <f bes> <f bes> <f bes> <f bes> }
    | g bes bes, as' g bes bes, as' g8 r r4
    | r2 r4 r8 d\p
    | es( bes c as) bes4( c8-.) as-.
    | g( bes des c) des4( c)
    | des1(
    | d!2 c)
    | b16-.\f \repeat unfold 7 { <b d>-. } \repeat unfold 8 { <c d> }
    | <b d> \repeat unfold 7 { <d b'> } \repeat unfold 8 { <d a'> }

    % 40
    | \repeat unfold 2 { <d b>[ <d b> <d b> <d b>] } 
    a'8[ a] a8.[(\trill g32 a)]
    | b8 g, r g32( a b c) d8[ a'] a8.[(\trill g32 a)]
    | b8 <d, b'> r <d a'> r <d b'> r <d a'>
    | <d b'> <d b'> r b' c8.(\trill b32 c) d8-. c-.
  }

  \alternative {
    {
      | b8[-. c]-. b[-. fis']-. g4 r
      | r8 fis,-.\p g4-. r8 fis'-. g4-.
      | r8 fis,-. g-. gis-. a-. ais-. b-. s
    }
    {
      | b8[-. c]-. b[-. fis']-. g4 r
    }
  }

  \repeat volta 2 {
    r2 r4 r8 d,-.\f

    % 50
    | b4( c8)-. a-. gis( b e) f!-.
    | d4( e8 c) b4( d8 c)
    | b4( d8 c) b4 r8 d'-.\p
    | b4-. r8 c-. a4-. r8 g'!-.
    | e4-. r8 cis-.\f d4( e8-.) cis-.
    | d4 r8 b c!4( d8)-. b-.
    | c-. f,-. e4-. r2
    | r4 r8 a'( ~ a16 f d8) r4
    | r r8 b'!( ~ b16 gis d8) c( b)
    | a dis,4 dis8 e( b c d)

    % 60
    | e e( f cis') d( e f) f ~
    | f e16 d e8 fis g4 r8 g ~
    | g f!16 e f8 gis a4 r8 a ~
    | a g!16 fis g8 ais b4. a8-.
    | fis4( g8)-. e-. fis( dis e b)
    | a4( ais8) e'16 e, fis8[( g] fis[) a'!]\p
    | fis8.(\trill e32 fis) g8( e fis dis e b)
    | a4( ais8) e'16 e, fis8( g fis g)
    | fis( g fis g) fis4 r
    | <gis, e'>4\f( <a dis>) <gis e'>4. e'8

    % 70
    | dis fis4\fz dis16 b e fis gis a b8 gis16 e
    | dis8 fis4\fz dis16 b e8 e4\fz gis16 e
    | dis16. e32 fis16. gis32 a16. fis32 a16. fis32 
    e16. fis32 gis16. a32 b16. gis32 b16. gis32
    | a16. cis32 gis16. b32 fis16. a32 fis16. dis32 e8 b'4\fz gis16 e
    | fis16. a32 fis16. dis32 b16. dis32 fis16. dis32 e8 e4\fz gis16 e
    | dis16. e32 fis16. gis32 a16. fis32 a16. fis32 
    e16. fis32 gis16. a32 b16. gis32 b16. gis32
    | a16. cis32 gis16. b32 fis16. a32 fis16. dis32 e8 b'4\fz gis16 e
    | fis16. a32 fis16. dis32 b16. dis32 fis16. dis32 e8 e4\fz b'8
    | b, a'4\fz fis16 dis e8 e4\fz e16(\p fis)
    | g!4( a8) fis e16( dis e fis) g8 g

    % 80
    | fis[( a] c![ a16 fis)] g8 b4 e,16(\pp fis)
    | g4( a8) fis e16( dis e fis) g8 g
    | g r g r g r g d'!-.\f
    | g,4( a8) <g, f'>-. <g e'>4-. r8 g-.\p
    | c-. e-. d-. c-. b4 r8 b'-.
    | c( bes a b) c4 r8 c,-.\f
    | c-. r <g f'> r <g e'>4 r
    | r4 r16. g32 a16. b32 c16. d32 e16. f32 g8 g-.
    | e4( f8) d-. c4-. r8 c' ~
    | c f e r r c,4 <e c'>8

    % 90
    | <d b'>4.\fz d8-. e[-. f]-. g[-. <e c'>]-.
    | <d b'>4.\fz b'8-. bes-. a-.g-. g-.
    | a-. bes-. c-. c-. bes4( g8) e-.
    | f-. g-. a-. d,-. e-. f-. g4
    | a2 d,4 r8 e'-.
    | cis8.(\trill b32 cis) d8-. b-. c8.( d32 c) b8 g ~
    | g16[ bes( a g]) f8[ f]( e[ es]) d[ g'](
    | fis4 f) e8.( f32 e) d8-. c-.
    | <d, b'> r <d b'> r <d b'> r r\fermata c'\p ~
    | c b16 a b8 cis d4 r8 e-.\fz

    % 100
    | d4. c!8-.\fz b4. a8-.\fz
    | g4. c,8-.\fz e4( f8) d-.
    | <c e>16-.\f \repeat unfold 7 { <c e>-. } \repeat unfold 8 { <d f> }
    | e e e e \repeat unfold 4 { <c e>-. } \repeat unfold 8 { <d f> }
    | e4 r8 \acciaccatura d'16 c( b32 c) b8( f' e d)
    | c4 r8 \acciaccatura f16 e( d32 e) d8 b b b
    | c8[ g] a c4 e,8[ f d]
    | c2 fis'4.\fermata r8\fermata
    | <g,, f'!>2 <d'' f>4.\fermata e8-.\p
    | c4-. r8 d-. g,4-. r8 c-.

    % 110
    | e,4-. r8 e-. f4-. r8 cis'-.
    | d4-. r8 e-. f4-. r
    | \acciaccatura g,,8 g'4 r \acciaccatura g,8 g'4 r
    | as,2( c'
    | as as')
    | es( c
    | a! fis)
    | c' r
    | e,!( f4) d
    | <c e>16\f-. \repeat unfold 7 { <c e>-. } \repeat unfold 8 { <d f> }

    % 120
    | e16 e e e \repeat unfold 4 { <c e> } \repeat unfold 8 { <d f> }
    | e \repeat unfold 7 { <e c'> } f'8[ f] f8.[(\trill e32 f])
    | e8[ e] e8.[(\trill d32 f]) 
    f8[ f] f8.[(\trill e32 f])
    | e8 e e e f8.(\trill e32 f) g8-. f,-.
  }

  \alternative {
    {
      | e8[-. b']-. c[-. f]-. e4 r8 b-.\p
      | c4-. r8 b,-. c4-. r8 b'-.
      | c4-. r r2	    
    }
    {
      | e,8[-. b']-. c[-.<d f>]-. <c e>4-. <d, b'>-.
      | <e c'>-. r r r8
    }
  }

  \bar "|."
}

% End op76-n3-lys/3/i-violin2.ily


% Begin op76-n3-lys/3/i-viola.ily
% Movement I. Allegro. Part: Viola. See score, page 1.
\version "2.18.0"
violaFirstMov =  \relative g' {
  \key c \major
  \clef alto

  \noTupletBracket
  \tupletSpan 4

  \repeat volta 2 {
    g8-.\f
    | c4( d8)-. b-. c4-. r8 d,-.\p
    | g,-. c-. b-. a-. g4 r8 g'-.
    | e4( f8)-. d-. c4 r8 g-.\f
    | a-. r <b d>-. r <c e>4 r8 g-.
    | e4( f8)-. d-. c4 r8 e'-.
    | c4( d8)-. g,-. e4-. r16. c32 d16. e32
    | f16.[ g32 a16. b32] c8[ c] ~ c[ f] e[ <g, g'>]
    | \repeat unfold 2 { <g f'>4.\fz b8-. c-. d-. e-. g-. }

    % 10
    | <g, f'>4.\fz d'8-. e[-. d-.] c16.[ e32 d16. c32]
    | b16. f'32 e16. d32 c16. e32 d16. c32 b16. f'32 e16. d32 c16. e32 d16. c32
    | b16. g32 c16. g32 b16. g32 c16. g32 b4 r8 d-.\p
    | b4( c8)-. a-. g4-. r8 d''-.
    | b4( c8-.) a-. g4. dis8
    | e4. b8 c4. d8
    | e2 d ~
    | d4 g,8( g') g4 e
    | fis r r r8 c-.
    | b[( cis)] d[-. d-.] \preNaturalTrill b8.[(^\naturalTrill a32 b)] c8[-. a-.]

    % 20
    | b[ g] fis[ d] a'8.[(\trill g32 a)] g8[-. g-.]
    | \repeat unfold 2 { a8.[(\trill\fz g32 a)] g8[-. g-.] }
    | a4\ff <d a'>8 <d a'> <d a'> r r4
    | r2 r4 r8 g\fz ~
    | g fis16 e fis8 e\fz ~ e d16 cis d8 c16 b
    | a8 b16 a g8 g-.\fz g4( fis8) c'-.
    | b16-.\f g-. g-. g-. g-. g-. g-. g-. d a' a a a a a a
    | b g g g g g g g d a' a a a a a a
    | b g' g g g g g g fis fis fis fis fis fis fis fis
    | g\fz g g g g g g g fis fis fis fis fis fis fis fis

    % 30
    | g\ff g g g g g g g f! f f f bes, bes bes bes
    | es g g bes bes as as f es g g bes bes as as f
    | g8-. bes-. bes-. bes-. bes r r4
    | r r8 bes,-.\p g4( as8-.) f-.
    | es4. d8-. es-. es'4( d8)
    | es4 bes8( as) g4( as)
    | bes4.( g8) bes4.( g8)
    | b!2( a!)
    | g16-.\f g-. g-. g-. g g g g d a' a a a a a a
    | b g g g g g g g d a' a a a a a a

    % 40
    | b b d d g, g b b c c a a d,8 d'32( c b a)
    | g8[ b'] b8.[(\trill a32 b)] a8[ d,] r d32( c b a)
    | g8 g' r fis r g r fis
    | g g r b, c8.(\trill b32 c) d8-. d-.
  }

  \alternative {
    {
      | d8-.[ fis-.] g[-. c,16( a)] b4 r8 d-.\p
      | b4-. r8 d'-. b4-. r8 d,-.
      | b4-. r r r8 s
    }
    {
      | d8[-. fis]-. g[-. c,16( a)] b4 r8 d-.\p
    }
  }

  \repeat volta 2 {
    | b4( c8)-. a-. g4 r8 b-.\f
    | gis4( a8)-. dis,-. e8( gis4) d'8-.

    % 50
    | b4( c8 a) gis4( b8 a)
    | gis4( b8 a) gis4 r
    | r8 d'-.\p b4-. r8 e-. c4-.
    | r8 g'-. e4-. r8 bes'-.\f g( a)
    | f4 r r8 a-. f( g)
    | g[-. b]-. c[-. d,]-. g,4 r8 c
    | b( e d cis) d4 r8 d
    | c!( f e dis) e4 r8 e,
    | dis( c' b a) \stemUp e( f'! e d!) \stemNeutral
    | c( bes a g) \stemDown f( e d) d''-. \stemNeutral

    % 60
    | b!4( c8)-. a-. g4 r8 e'
    | cis8.(\trill b32 cis) d8-. b-. a4 r8 fis'
    | dis8.(\trill cis32 dis) e8-. c!-. b4 b,16-. b'-. b,-. b'-.
    | b,-. b'-. b,-. b'-. b, b' b, b' b, b' b, b' b,8 g'
    | fis4( g8) g16 e dis8( e[ dis)] b16[-.\p b'-.]
    | b,-. b'-. b,-. b'-. b, b' b, b' b, b' b, b' b,8 g'
    | fis4( g8) g16 e dis8( e dis e)
    | dis( e dis e) dis4 r
    | r <e, b'>2\fz <e b'>4 ~
    | <e b'> <e b'>2\fz <e b'>4 ~

    % 70
    | <e b'> <e b'>2\fz <e b'>4 ~
    | <e b'> <e b'>2\fz <e b'>4 ~
    | <e b'> <e b'>2\fz <e b'>4 ~
    | <e b'> <e b'>2\fz <e b'>4 ~
    | <e b'> <e b'>2\fz <e b'>4 ~
    | <e b'> <e b'>2\fz <e b'>4 ~
    | <e b'> <e b'>2\fz <e b'>4 ~
    | <e b'> <e b'>2\fz <e b'>4
    | e8\p e' e e e, e' e e
    | e, e' e e e, e' e e

    % 80
    | e,\pp e' e e e, e' e e
    | e r e r e r e\noBeam g-.\f
    | c4( d8)-. b-. c4-. r8 d,-.\p
    | g,-. c-. b-. a-. g4 r8 g'-.
    | e4( f8)-. d-. c4 r8 g-.\f
    | a-. r <b d>-. r <c e>4 r8 g-.
    | e4( f8)-. d-. c4 r8 e'-.
    | c4( d8)-. g,-. e4-. r16. c32 d16. e32
    | f16.[ g32 a16. b32] c8[ c] ~ c[ f] e[ <g, g'>]
    | <g f'>4.\fz b8-. c[-. d]-. e[-. <g, g'>-.]

    % 90
    | <g f'>4.\fz f'8-. g-. f-. e-. e-.
    | f-. g-. a-. f-. g4( e)
    | d8-. e-. f-. b,-. c-. d-. e-. e,-.
    | f4.( fis8 g4) r
    | r r8 f'-. e[( fis]) g[-. g]-.
    | \preNaturalTrill e8.(^\naturalTrill d32 e) f!8[ d] e[ c] b[ b]
    | c8.(\trill b32 c) d8.(\trill c32 d) e8 c' b c
    | d r <g,, f'> r <g f'> r r\fermata a'-.\p
    | f4( g8) e-. d-.[ a'] d[ c]\fz ~
    | c b16 a b8 a\fz ~ a g16 fis g8 f16 e

    % 100
    | d8 e16 d c8 c-.\fz c4( b8) f'-.
    | e16\f g-. g-. g-. g-. g-. g-. g-. g2:16
    | g1:16
    | g4 r8 \acciaccatura f16 e16( d32 e) f8-. b-. b-. b-.
    | c4 r8 g f f d d
    | e4 r r8 c d f
    | fis2.\fermata r4\fermata
    | <g, d'>2.\fermata r8\fermata r
    | r8 g'-.\p e4-. r8 f-. d4-.
    | r8 e-. c4-. r8 cis-. d4-.

    % 110
    | r8 e-. f4-. r8 gis-. a4-.
    | r4 \grace { e,16[( g] } c4) r \grace { d,16[( f] } b4)
    | r4 c,2 es'4 ~
    | es c2 c'4 ~
    | c fis,2 es4 ~
    | es c2 a!4 ~
    | a a'2 r4
    | c,2( <b d>4) b
    | c16\f g' \repeat unfold 30 { g }
    | g8 e c e' d d d8.(\trill c32 d)

    % 120
    | c8 c c8.(\trill b32 c) 
    d8 d d8.(\trill c32 d)
    | c8 e, g e f8.(\trill e32 f) g8-. d-.
  }

  \alternative {
    {
      | e8-.[ d-.] c-.[ <g d'>-.] <g e'>4 r
      | r8 g'-.\p e4-. r8 g,-. e4-.
      | r8 g'-. e-. f-. d-. e-. c-. d-.
    }
    {
      | e-.[ d-.] c-.[ <g d'>-.] <g e'>4-. <g d'>-.
      | <g e'>-. r r r8
    }
  }

  \bar "|."
}

% End op76-n3-lys/3/i-viola.ily


% Begin op76-n3-lys/3/i-violoncello.ily
% Movement I. Allegro. Part: Cello. See score, page 1.
\version "2.18.0"
celloFirstMov =  \relative b {
  \key c \major
  \clef bass

  \noTupletBracket
  \tupletSpan 4

  \repeat volta 2 {
    b8-.\f
    | c4( f,8)-. g-. c,4-. r8 b-.\p
    | c-. a-. d-. d-. g,4 r
    | r2 r4 r8 e'-.\f
    | f-. r g-. r c,4 r8 e-.
    | c4( d8)-. g,-. e4-. r
    | R1
    | r4 r16. c32 d16. e32 f16. g32 a16. b32 c8 c
    | \repeat unfold 3 { <c, c'>2\fz ~ <c c'>8 r r4 }

    % 11
    | g'16. g'32 a16. b32 c8 r g,16. g'32 a16. b32 c8 r
    | g,16. g32 g16. g32 g16. g32 g16. g32 g4 r8 b'-.\p
    | g4( a8)-. d,-. g4-. r
    | R1
    | r2 r4 r8 bes,-.
    | a4( bes8)-. g-. fis2
    | g4( b!8) g e e' cis a
    | \repeat unfold 8 { d16 d' d, d' }

    % 20
    | d, d' d, d' d,8 b' c8.[\fz\trill( b32 c]) b8[-. b]-.
    | c8.[\fz\trill( b32 c]) b8[-. b]-.
    c8.[\fz\trill( b32 c]) b8[-. g]-.
    | fis4\ff fis,8 fis fis r r4
    | R1
    | r2 r4 r8 c'\fz ~
    | c b16 a b8 cis\fz d2
    | g,8\f g' r g,16 b d8 fis' r fis
    | g g,, r g16 b d8 fis' r fis
    | g g,, r g16 b d8-. fis-. a-. fis-.
    | g,-.\fz g'-. bes-. g-. d,-. fis'-. a-. fis-.

    % 30
    | g16\ff g g g g g g g d d d d d d d d
    | es es es es d d d d es es es es d d d d
    | es8-. d-. es-. d-. es r r bes-.\p
    | g4( as8-.) f-. es2 ~
    | es4. bes'8-. g4( as8-.) f-.
    | es1 ~
    | es
    | d!
    | g8\f g' r g,16 b! d8 fis' r fis
    | g g,, r g32( a b c) d8 fis' r fis

    % 40
    | g g,, r g32( a b c) d8 fis' fis8.[\trill( e32 fis)]
    | g8[ g] g8.[(\trill fis32 g) ]
    fis8[ fis] fis8.[(\trill e32 fis) ]
    | g8 g r fis r g r fis
    | g g r b, c8.[(\trill b32 c]) d8[-. d,]-.
  }

  \alternative {
    {
      | g8[-. d-.] g[-. d-.] g,4 r8 fis-.\p
      | g4-. r8 fis'-. g4-. r8 fis,-.
      | g4-. r r r8 s
    }
    {
      | g'8[-. d-.] g[-. d-.] g,4 r8 b'-.\p
    }
  }

  \repeat volta 2 {
    g4( a8-.) d,-. b4 r
    | e,1\f ~
    | e ~
    | e2. r4
    | r8 b''-.\p gis4-. r8 c-. a4-.
    | r8 e'-. cis4-. r2
    | r r4 r8 g-.\f
    | e f16 d c8-. b-. c4 r8 d
    | g,4 r r r8 e'
    | e,4 r r2
    | r4 r8 a gis( d' c b)
    | a( g! f e) d4 r
    | R1*3
    | r2 r4 r8 b'
    | c,16-. c'-. c,-. c'-. c, c' c, c' b2
    | r2 r4 r8 b\p
    | c,16-. c'-. c,-. c'-. c, c' c, c' b2 ~
    | b2. r4
    | <e, b'>2\fz( <e b'>\fz
    | <e b'>\fz) <e b'>\fz(
    | <e b'>-\markup { \italic { sempre } } <e b'>
    | <e b'>) <e b'>(
    | <e b'> <e b'>)
    | <e b'>( <e b'>
    | <e b'>) <e b'>(
    | <e b'> <e b'>)
    | <e b'>( <e b'>
    | <e b'>) <e b'>(
    | <e b'>4)\p r r2
    | R1*2
    | r2 r4 r8 b''-.\f
    | c4( f,8)-. g-. c,4-. r8 b-.\p
    | c-. a-. d-. d-. g,4 r
    | r2 r4 r8 e'-.\f
    | f-. r g-. r c,4 r8 e-.
    | c4( d8)-. g,-. e4-. r
    | R1
    | \grace s8 r4 r16. c32 d16. e32 f16. g32 a16. b32 c8 c
    | <c, c'>2\fz ~ <c c'>8 r r4
    | <c c'>1\fz
    | <c c'>2 cis\fz
    | d4 r r2
    | r \repeat unfold 14 { g16 g' g, g' }
    | g,8 r g r g r r\fermata r
    | R1
    | r2 r4 r8 f'\fz ~
    | f e16 d e8 fis-.\fz g4 g,
    | c\f r8 c,16 c' g8 b' r \acciaccatura c16 b16( a32 b)
    | c8 c,, r c16 c' g8 b' r \acciaccatura c16 b16( a32 b)
    | \repeat unfold 2 { c1:16 }
    | c8 e, f a g g g g,
    | a2.\fermata r4\fermata
    | b2.\fermata r8\fermata r
    | r8 b'-.\p c4-. r8 d-. g,4-.
    | r8 c-. e,4-. r8 e-. f4-.
    | r8 cis'-. d4-. r8 e-. f4-.
    | r \acciaccatura g,,8 g'4 r \acciaccatura g,8 g'4
    | r as,2 c'4 ~
    | c as2 \clef tenor as'4 ~
    | as es2 c4 ~
    | c \clef bass a!2 fis4 ~
    | fis c'2 r4
    | g,1
    | c4\f r8 c,16 c' g8 b' r8 \acciaccatura c16 b16( a32 b)
    | c8 c,, r c16 c' g8 b' r8 \acciaccatura c16 b16( a32 b)
    | c16 \noBeam \clef tenor g' g g g4:16 g2: 
    | g1: \clef bass 
    | c,8 c c e, f8.[(\trill e32 f)] g8[-. g-.]
  }

  \alternative {
    {
      | c,8-. g-. c-. g-. c,4 r
      | r8 b''-.\p c4-. r8 b,-. c4-.
      | r8 b'-. c-. a-. b-. g-. a-. fis-.
    }
    {
      | c8-. g-. c-. g-. c,4-. g'-.
      | c,-. r r r8
    }
  }

  \bar "|."
}

% End op76-n3-lys/3/i-violoncello.ily


#(set-global-staff-size 12)

\layout {
  \context {
    \Score
    \override BarNumber.font-size = #1
    \override BarNumber.padding = #3
  }
}

\score {
  <<
    \new StaffGroup = "strings" <<
      \new Staff = violinI <<
        \set Staff.midiInstrument = #"violin"
        \set Staff.instrumentName = "Violino I."
        \set Staff.shortInstrumentName = "Vl.I"

        \timeI
        \violinIFirstMov
        \new Voice = "markings" { \markingsI }
      >>

      \new Staff = violinII <<
        \set Staff.midiInstrument = #"violin"
        \set Staff.instrumentName = "Violino II."
        \set Staff.shortInstrumentName = "Vl.II"

        \timeI
        \violinIIFirstMov
      >>

      \new Staff = "viola" <<
        \set Staff.midiInstrument = #"cello"
        \set Staff.instrumentName = "Viola."
        \set Staff.shortInstrumentName = "Vla"

        \timeI
        \violaFirstMov
      >>

      \new Staff = "cello" <<
        \set Staff.midiInstrument = #"cello"
        \set Staff.instrumentName = "Violoncello."
        \set Staff.shortInstrumentName = "Vc."

        \timeI
        \celloFirstMov
      >>
    >>
  >>


% Begin op76-n3-lys/3/i-midi.ily
\version "2.18.0"

  \midi {
    \tempo 4 = 100
    }



% End op76-n3-lys/3/i-midi.ily


  \header {
    piece = \headerI
  }

  \layout { }
}


% Begin op76-n3-lys/3/ii-violin1.ily
% Movement II. Poco adagio cantabile. Part: Violin I. See score, page 7.
\version "2.18.0"
violinISecondMov =  \relative g' {
  \key g \major
  \clef violin

  \noTupletBracket

  g4.(\p a8
  | b4 a c b)
  | a8( fis g4) e'( d
  | c b) << { a4( b8 g) } { s8. s16\turn } >>
  | d'2 g,4.( a8
  | b4 a c b)
  | a8( fis g4) e'( d
  | c b) a( b8 g)
  | d'2 a4( b
  | a8 fis d4) c'( b

  % 10
  | a8 fis d4) d'( c
  | b4.) b8 cis4 cis8( d)
  | d2\fermata g4.\(\fz fis8
  | \appoggiatura fis8 e4 d\) e4.-\(\fz d8
  | \appoggiatura d8 c4 b-\) a4.(\p b16 c)
  | d8( e c a) g4-\( \acciaccatura b16 a8 g-\)
  | g2 g'4.\(\fz fis8
  | \appoggiatura fis8 e4 d\) e4.-\(\fz d8
  | \appoggiatura d8 c4 b-\) a4.(\p b16 c)
  | d8( e c a) g4-\( \acciaccatura b16 a8 g-\)

  % 20
  | g2 

  \bar "||" \break
  % Var. I

  b,16-.-\markup { \italic { sempre piano } } d-. g-. b-. d-. g-. fis-. e-.
  | d-. g-. b-. g-. fis-. d,-. fis'-. g-. gis( a c fis,) a( g b d,)
  | d( c e c) ais( b) fis( g) r g'( d' c) fis,-. c'( ais b)
  | r e,( b' a) d,-. a'( fis g) r c,( g' fis a g b g)
  | fis a cis d d,, e c! d b-. d-. g-. b-. d-. g-. fis-. e-.
  | d-. g-. b-. g-. fis-. d,-. fis'-. g-. gis( a c fis,) a( g! b d,)
  | d( c e c) ais( b) fis( g) r g'( d' c) fis,-. c'( ais b)
  | r e,( b' a) d,-. a'( fis g) r c,( g' fis a g b g)
  | fis a cis d d,4 d,16( fis d' fis,) d( g d' g,)
  | d-. fis-. a-. cis-. d-. fis-. a-. d-. a fis d fis g d b g

  % 30
  | d fis a cis d fis a d b, d g b d,, a'' fis d,
  | e g b e g b g e a,, cis e g cis e g g,
  | fis d' a fis d e c! d b d g b d g b,, g'
  | c, g' e' g, b, g' d' g, c, e g c e g b,, g'
  | a, c d fis g b d g c,,\p d fis a c fis g a
  | b, g' c, g' e, g' cis,, e' d, g b d d, c'! fis c
  | b g' d b g d b d \tuplet 6/4 { g, b d g b d } g b, b, g'
  | c, g' e' g, b, g' d' g, c, e g c e g b,, g'
  | a, c d fis g b d g c,,\p d fis a c fis g a
  | b, g' c, g' e, g' cis,, e' d, g b d d, c'! fis c

  % 40
  | b g' d b g8 r 

  \bar "||" \break
  % Var. II

  r8 d'( b fis)
  | g g'4( fis8) r e4 d8 ~
  | d c4( b8) r cis4( d8)
  | e fis4( g8) d' c4 b8 ~
  | b a g16( fis e d) r8 d( b fis)
  | g g'4( fis8) r e4 d8 ~
  | d c4( b8) r cis4( d8)
  | e fis4( g8) d' c4 b8 ~
  | b a g16( fis e d) r8 d4( cis8)
  | d( fis a fis) d e4 d8 ~

  % 50
  | d c!( b a) gis16( a b a) c( b e d)
  | cis( d e d) g( fis a g) b4 a16( g fis g)
  | g4( fis) \acciaccatura fis8 e16( dis e g) cis,8 d ~
  | d c!4( b8) \acciaccatura d8 c16( b c e) ais,8 b ~
  | b a!4( g8) e'16( dis e dis e8 d16 c)
  | b8( a c e) g,4( fis)
  | g r \acciaccatura fis'8 e16( dis e g) cis,8 d ~
  | d c!4( b8) \acciaccatura d8 c16( b c e) ais,8 b ~
  | b a!4( g8) e'16( dis e dis e8 d16 c)
  | b8( a c e) g,4( fis)
  % 60
  | g4 r

  \bar "||" \break
  % Var. III

  r8 e( b cis)
  | d8 g4 fis8 e a4 g8
  | c,4( b) gis'8( a fis g)
  | e( fis dis e) c cis4 a8
  | d2 r
  | r8 g'4 fis8 r a4 g8
  | fis e'4 d c b8 ~
  | b a4 g8 ~ g16( fis g fis)
  << { s8 cis d2 } \\ { g8 g, fis2 } >> r2
  | R1*3
  | r2 b8( c cis d) ~
  | d c!4 b8 c( b bes a)
  | g-. g( fis f) e( g fis a)
  | g( b c e) g,4( fis)
  | g r b8( c cis d) ~
  | d c!4 b8 c( b bes a)
  | g g( fis f) e( g fis a)
  | g( b c e) g,4( fis)

  | g r

  \bar "||" \break
  % Var. IV

  g4.( a8
  | b4 a c b)
  | a8( fis g4) e'( d
  | c b) << { a4( b8 g) } { s8. s16-\turn } >>
  | d'2 g4.( a8
  | b4 a c b)
  | a8( fis g4) e'( d
  | c b) << { a4( b8 g) } { s8. s16-\turn } >>
  | d'2 a4( b
  | a8 fis d4) c'( b
  | a8 fis d4) d'( c
  | b4.) b8 cis4 cis8( d)
  | d2 g4.\( fis8
  | \appoggiatura fis8 e4 d\) e4.-\( d8
  | \appoggiatura d8 c4 b-\) a4.( b16 c)
  | d8( e c a) g4-\( \acciaccatura b16 a8 g-\)
  | g8( a16 b c d e fis) g4.\( fis8
  | \appoggiatura fis8 e4 d\) e4.-\( d8
  | \appoggiatura d8 c4 b-\) a4.( b16 c)
  | d8( e c a) g4-\( \acciaccatura b16 a8. g16-\)
  | g2 ~ g4. f8(\pp
  | e2) d ~
  | d8 c4 b a8(-. a-. a)-.
  | << { a1\fermata } { s2\< s4\!\> s4\! } >>
  | b1\fermata\pp    

  \bar "|."
}

% End op76-n3-lys/3/ii-violin1.ily


% Begin op76-n3-lys/3/ii-violin2.ily
% Movement II. Poco adagio cantabile. Part: Violin II. See score, page 7.
\version "2.18.0"
violinIISecondMov =  \relative b {
  \key g \major
  \clef violin

  \noTupletBracket

  b4.(\p d8
  | g4 fis a g)
  | c,( b) c'( b
  | fis g) e2(
  | d) b4.( d8
  | g4 fis a g)
  | c,( b) c'( b
  | fis g) e2(
  | d) fis4( g
  | fis) r fis( g

  % 10
  | fis) r b( a
  | g2.) g8( fis)
  | fis2\fermata <g, g'>4.\fz g'8
  | g8.( a16) b4 c4.(\fz b8)
  | fis4( g) fis4.(\p g16 a)
  | g4( e8 a) g4( fis)
  | g2 <g, g'>4.\fz g'8
  | g8.( a16) b4 c4.(\fz b8)
  | fis4( g) fis4.(\p g16 a)
  | g4( e8 a) g4( fis)

  % 20
  | g2

  \bar "||" \break
  % Var. I

  g4.( a8)
  | b4( a c b)
  | a8( fis g4) e'( d
  | c b) << { a( b8 g) } { s8. s16\turn } >>
  | d'2 g,4.( a8)
  | b4( a c b)
  | a8( fis g4) e'( d
  | c b) << { a( b8 g) } { s8. s16\turn } >>
  | d'2 a4( b)
  | a8( fis d4) c'( b)

  % 30
  | a8( fis d4) d'( c
  | b4.) b8 cis4 cis8( d)
  | d2 g4.-\(\fz fis8
  | \appoggiatura fis8 e4 d4-\) e4.-\(\fz d8
  | \appoggiatura d8 c4 b-\) a4.(\p b16 c)
  | d8( e c a) g4-\( \acciaccatura b8 a g-\)
  | g4 r g'4.-\(\fz fis8
  | \appoggiatura fis8 e4 d4-\) e4.-\(\fz d8
  | \appoggiatura d8 c4 b-\) a4.(\p b16 c)
  | d8( e c a) g4-\( \acciaccatura b8 a8. g16-\)

  % 40
  | g4 r

  \bar "||" \break
  % Var. II

  b,4.( c8
  | d4 c) fis( g
  | fis8 a4 g8) g4( fis
  | e d) fis( g
  | fis) r b,4.( c8
  | d4 c) fis( g
  | fis8 a4 g8) g4( fis
  | e d) fis( g
  | fis) r fis( g)
  | fis2 fis4( g)

  % 50
  | fis2 <a, fis'>4( <a d>)
  | <g d'>2 g'4.( b8)
  | \stemUp b4( a) b( a \stemNeutral
  | g fis) g4.( fis8
  | e4 d) c'16( b c b c8 b16 a)
  | g4( e8 c) b4( c)
  | b r b'( a
  | g fis) g4.( fis8
  | e4 d) c'16( b c b c8 b16 a)
  | g4( e8 c) b4( c)

  % 60
  | b r

  \bar "||" \break
  % Var. III

  r2
  | R1
  | fis'8 e'4 d c b8 ~
  | b a4 g g g8
  | fis2 r8 e( b cis)
  | d1 ~
  | d8 c'4 b16( a) gis8( a fis g)
  | e( fis dis e) c cis4 a8
  | d2 fis4( g)
  | fis r a( g

  % 70
  | fis) r d( fis)
  | g2 ~ g8 bes( a g)
  | fis2 e4.( d8)
  | gis( a fis g) r2
  | r r8 e( d fis)
  | r e4( c8 b4 c)
  | b r e4.( d8)
  | gis8( a fis g) r2
  | r r8 e( d fis)
  | r e4( c8 b4 c)

  % 80
  | b r

  \bar "||" \break
  % Var. IV

  b4( cis
  | d2) a'4( g)
  | dis( e) g8.( a16) b4
  | e,8.( fis16 g2) g4
  | fis2 b4( cis
  | d2) a'4( g)
  | dis( e) g8.( a16 b4)
  | e,8.( fis16 g2) g4
  | fis2 fis4( g
  | fis) r e8( fis g) g-.

  % 90
  | fis4 r r8 b4 a8 ~
  | a d,( g fis e g fis e)
  | fis2 g8( a b) d ~
  | d c4 b8 e,( fis g gis)
  | a4( g!2) fis8( g16 a)
  | g4 e8( a) g4( fis)
  | g r b8( c ais b)
  | gis( a! fis g) g4.( f8)
  | e( fis g fis) e4 d ~

  % 100
  | d8 b( c e b4) \acciaccatura d8 c4
  | b4.( c8) d( cis d) d
  | d4(\pp c!2 b8 a)
  | g2( fis8) fis[(-. fis-. fis-.)]
  | << { fis1\fermata } { s2-\< s4-\!-\> s4-\! } >>
  | g1\fermata\pp

  \bar "|."
}

% End op76-n3-lys/3/ii-violin2.ily


% Begin op76-n3-lys/3/ii-viola.ily
% Movement II. Poco adagio cantabile. Part: Viola. See score, page 7.
\version "2.18.0"
violaSecondMov =  \relative g {
  \key g \major
  \clef alto

  g4\p r
  | r2 d'4(-. d-.)
  | fis,8( a g4) r2
  | a4( b e g,)
  | fis2 g4 r
  | r2 d'4(-. d-.)
  | fis,8( a g4) r2
  | a4( b e g,)
  | fis2 d'4 d
  | d r a( g8 b

  % 10
  | d4) r d( e8 fis
  | g4) g, e' e8( d)
  | d2\fermata <g, d'>\fz
  | e'8.( fis16) g4 g4.\fz g8
  | <d a'>4-. <d b'>-. d2\p
  | g,4( e'8 c) b4-\( \acciaccatura d8 c4-\)
  | b2 <g d'>2\fz
  | e'8.( fis16) g4 g4.\fz g8
  | <d a'>4-. <d b'>-. d2\p
  | g,4( e'8 c) b4-\( \acciaccatura d8 c4-\)

  % 20
  | b2

  \bar "||" \break
  % Var. I

  r2
  | R1*19

  % 40
  | r2

  \bar "||" \break
  % Var. II

  r2
  | r d, ~
  | d4 g r2
  | r d ~
  | d4 r r2
  | r d ~
  | d4 g r2
  | r d2 ~
  | d4 r d2 ~
  | d1 ~

  % 50
  | d2 <d a'>4( fis)
  | g2( e)
  | d r
  | R1
  | \grace s8 r2 fis4.(\fz g16 a)
  | b8( c) <c, c'>4 d2
  | g4 r r2
  | R1
  | \grace s8 r2 fis4.(\fz g16 a)
  | b8( c) <c, c'>4 d2

  % 60
  | g4 r

  \bar "||" \break
  % Var. III

  g'4.( a8)
  | b4( a c b)
  | a8( fis g4) e'( d
  | c b) << { a4( b8 g) } { s8. s16-\turn } >>
  | d'2 g,4.( a8)
  | b4( a c b)
  | a8( fis g4) e'( d
  | c b) << { a4( b8 g) } { s8. s16-\turn } >>
  | d'2 a4( b)
  | a8( fis d4) c'( b)

  % 70
  | a8( fis d4) d'( c
  | b4.) b8 cis4 cis8( d)
  | d2 g4.( fis8)
  | \appoggiatura fis16 e4( d) e4.( d8)
  | \appoggiatura d16 c4( b) a4.( b16 c)
  | d8( e c a) g4-\( \acciaccatura b16 a8. g16-\)
  | g8( a16 b c d e fis g4.)( fis8)
  | \appoggiatura fis16 e4( d) e4.( d8)
  | \appoggiatura d16 c4( b) a4.( b16 c)
  | d8( e c a) g4-\( \acciaccatura b16 a8. g16-\)

  % 80
  | g4 r

  \bar "||" \break
  % Var. IV

  g,2
  | g4 fis2 g4(
  | fis e) c'( b
  | c d e2)
  | d4 r g2 ~
  | g4 fis2 g4(
  | fis e) c'( b
  | c d e2)
  | fis,4 r d'( cis)
  | d4( c!8 b) a4( g8 cis)

  % 90
  | d4.( c!8) b( gis a fis)
  | g( a b a g b a g)
  | a4 r d8( c b) b
  | c-. e( fis) g ~ g g,16( a b8 e,)
  | e( fis g fis) e4 d ~
  | d8 g4 e'8 b4-\( \acciaccatura d8 c4-\)
  | b4 r e4. d8 ~
  | d c4 b8 ais( b c! gis)
  | a!( dis, e fis) g g( fis a)
  | g( b e, c') d,( g fis) fis

  % 100
  | << { g8 s4. } \\ { g,8( b d e) } >> f( e f b,)
  | c(\pp d e fis!) g( fis g f)
  | e4 d c8 <c es>(-. <c es>-. <c es>-.)
  | << { es1\fermata } { c1 } { s2-\< s4-\!-\> s4-\! } >>
  | <b d>1\fermata\pp

  \bar "|."
}

% End op76-n3-lys/3/ii-viola.ily


% Begin op76-n3-lys/3/ii-violoncello.ily
% Movement II. Poco adagio cantabile. Part: Cello. See score, page 7.
\version "2.18.0"
celloSecondMov =  \relative g {
  \key g \major
  \clef bass

  g4\p r
  | r2 fis4( g)
  | d g, r2
  | d'4( g c, cis)
  | d2 g4 r
  | r2 fis4( g)
  | d g, r2
  | d'4( g c, cis)
  | d2 d4 d
  | d r d d

  % 10
  | d r b( c8 d)
  | e2 a,4 a
  | d2\fermata b'4.\fz b8
  | c4 g c,4.\fz g'8
  | d4 g c,2\p
  | b4( c d) d
  | g,2 b'4.\fz b8
  | c4 g c,4.\fz g'8
  | d4 g c,2\p
  | \stemUp b4( c d) d \stemNeutral

  % 20
  | g,2

  \bar "||" \break
  % Var. I

  r2
  | R1*19

  % 40
  | r2

  \bar "||" \break
  % Var. II

  g'4.(\p a8
  | b4 a) c( b
  | a8 fis g4) e'( d
  | c b) << { a4( b8 g) } { s8. s16-\turn } >>
  | d'2 g,4.(\p a8
  | b4 a) c( b
  | a8 fis g4) e'( d
  | c b) << { a4( b8 g) } { s8. s16-\turn } >>
  | d'2 a4( b)
  | a8( fis) d4 c'( b)

  % 50
  | a8( fis) d4 d'( c
  | b4.) b8 cis4 cis8( d)
  | d2 g4.-\( fis8
  | \acciaccatura fis8 e4 d-\) e4.-\( d8
  | \acciaccatura d8 c4 b-\) a4.\fz( b16 c)
  | d8( e c a) g4\( \acciaccatura b8 a8. g16\)
  | g8( a16 b c d e fis) g4.-\( fis8
  | \acciaccatura fis8 e4 d-\) e4.-\( d8
  | \acciaccatura d8 c4 b-\) a4.\fz( b16 c)
  | d8( e c a) g4\( \acciaccatura b8 a8. g16\)

  % 60
  | g4 g,

  \bar "||" \break
  % Var. III

  r2
  | R1*7
  | r2 r8 d''-\( \acciaccatura c8 b[ a16 g]-\)
  | d4 r16 d( fis a) d8( dis e cis)

  % 70
  | d!4. c!4 b a8 ~
  | a d, g fis e es es, es'
  | d4 d, r2
  | r a''8( gis g fis)
  | e( e' dis d) cis4 c
  | b8( gis a c,) d2
  | g!4 r r2
  | r a8( gis g fis)
  | e( e' dis d) cis4 c
  | b8( gis a c, d2)

  % 80
  | g4 g,

  \bar "||" \break
  % Var. IV

  e'2(
  | d dis4 e)
  | b( e) c( g'
  | a g) c( cis)
  | d d, e'2(
  | d dis4 e)
  | b( e) \clef tenor c4( g'
  | a g) c,( cis)
  | d1 ~
  | d ~

  % 90
  | d ~
  | d ~
  | d4 e16( fis g a) b8( a g) g
  | g2 \clef bass c,4( b
  | a) e'8( d cis4 c)
  | b( c d) d,
  | g r r2
  | r ais8( b c! gis)
  | a!( dis, e d) cis( a c d,)
  | b'( gis a c) d2

  % 100
  | g1 ~
  | g\pp ~
  | g2 ~ g8 <g, g'>(-. <g g'>-. <g g'>-.)
  | << { g1\fermata } { g'1 } { s2-\< s4-\!-\> s4-\! } >>
  | <g, g'>1\pp\fermata

  \bar "|."
}

% End op76-n3-lys/3/ii-violoncello.ily


\score {
  <<
    \new StaffGroup = "strings" <<
      \new Staff = violinI <<
        \set Staff.midiInstrument = #"violin"
        \set Staff.instrumentName = "Violino I."
        \set Staff.shortInstrumentName = "Vl.I"

        \timeII
        \violinISecondMov
        \new Voice = "markings" { \markingsII }
      >>

      \new Staff = violinII <<
        \set Staff.midiInstrument = #"violin"
        \set Staff.instrumentName = "Violino II."
        \set Staff.shortInstrumentName = "Vl.II"

        \timeII
        \violinIISecondMov
      >>

      \new Staff = "viola" <<
        \set Staff.midiInstrument = #"cello"
        \set Staff.instrumentName = "Viola."
        \set Staff.shortInstrumentName = "Vla"

        \timeII
        \violaSecondMov
      >>

      \new Staff = "cello" <<
        \set Staff.midiInstrument = #"cello"
        \set Staff.instrumentName = "Violoncello."
        \set Staff.shortInstrumentName = "Vc."

        \timeII
        \celloSecondMov
      >>
    >>
  >>


% Begin op76-n3-lys/3/ii-midi.ily
\version "2.18.0"

  \midi {
    \tempo 4 = 48
    }



% End op76-n3-lys/3/ii-midi.ily


  \header {
    piece = \headerII
  }

  \layout { }
}


% Begin op76-n3-lys/3/iii-violin1.ily
% Movement III. Menuetto. Part: Violin I. See score, page 10.
\version "2.18.0"
violinIThirdMov =  \relative c'' {
  \key c \major
  \clef violin

  \repeat volta 2 {
    c4\f
    | b( c) e
    | g,2( c4)
    | d,2( a'4)
    | g,4. a'8[( g f)]
    | f4( e) c'
    | b( c) e
    | f,( e) a8( c)
    | e4( d) g-.
    | fis( g a)

    % 10
    | gis( a) c8( a)
    | g!2 a8( fis)
    | g4 r fis16( g8.)
    | cis,16( d8.) ais16( b8.) fis16( g8.)
    | d2 g4
    | a a8( b c d)
    | c4( b) b'-.
    | g-. d-. b-.
    | g2 d'8( b)
    | \acciaccatura b8 a4 a8( g a b)

    % 20
    | g4 r
  }

  \repeat volta 2 {
    d'4
    | cis( d) f!
    | c!( b) g' ~
    | g es f ~
    | f d es ~
    | es d c ~
    | c b g\p
    | fis( g) d
    | es( d) g
    | fis( g) d

    % 30
    | es( d) f!
    | e!( f) r
    | r r c'\f
    | b( c) e
    | g,2( c4)
    | d,2( a'4)
    | g,4. a'8[( g f)]
    | f4( e) r
    | r r c' ~
    | c b r

    % 40
    | r r d ~
    | d cis f
    | e( f a)
    | bes( a f)
    | a( g) c
    | b!( c d)
    | cis( d) f8( d)
    | c!2 d8( b)
    | c4 r b16( c8.)
    | fis,16( g8.) dis16( e8.) b16( c8.)

    % 50
    | g2 c4
    | d d8( e f g)
    | f4( e) e'-.
    | c-. g-. e-.
    | c2 g'8( e)
    | \acciaccatura e8 d4 d8( c d e)
    | c4 r
  }

  \repeat volta 2 {
    e,4\p
    | c'2( a4)
    | f2( d4)
    | b b8( c d e)

    % 60
    | c4( a) e'
    | c'2( a4)
    | f2( e4)
    | dis dis8( e fis dis)
    | e4 r
  }

  \repeat volta 2 {
    e4
    | c'2( a4)
    | f2( d4)
    | bes a8( cis e g)
    | f4( d) d\f
    | d'2( b!4)

    % 70
    | gis2( e4)
    | a2( e4)
    | c( b a)
    | gis( b dis)
    | e( gis b)
    | e2. ~
    | e2\fermata e,4-.\pp
    | cis'2( a4)
    | e-. r e-.
    | d'2( b4)

    % 80
    | e,4-. r e-.
    | e'( cis a)
    | fis'( d b)
    | a2.(
    | gis4) r e-.
    | cis'2( a4)
    | e-. r e-.
    | d'2( b4)
    | e,-. r e-.
    | e'( cis a)

    % 90
    | fis'( d b)
    | a2( \slashedGrace cis8 b4)
    | a4 r e
    | c'!2( a4)
    | f!2( d4)
    | b b8( c d e)
    | c4( a) e'
    | c'2( a4)
    | f2 a,4(
    | c d b)

    % 100
    | a r
  }
}

% End op76-n3-lys/3/iii-violin1.ily


% Begin op76-n3-lys/3/iii-violin2.ily
% Movement III. Menuetto. Part: Violin II. See score, page 10.
\version "2.18.0"
violinIIThirdMov =  \relative e' {
  \key c \major
  \clef violin

  \repeat volta 2 {
    r4
    | R2.
    | e4-.\f e-. r
    | a,-. a-. r
    | g2. ~
    | g4 r r
    | R2.
    | r4 r a'
    | c( b) d-.
    | d,2 e'4-.

    % 10
    | e,2 e'8( c)
    | b2 c8( a)
    | b4-. d,-. d-.
    | d-. d-. d-.
    | d d d
    | fis fis fis
    | g2 g'4-.
    | d-. b-. g-.
    | d2 r4
    | fis2.(

    % 20
    | g4) r
  }

  \repeat volta 2 {
    r4
    | R2.
    | r4 r g
    | as2.
    | g
    | fis
    | g2 d4\p
    | es( d) b!
    | c( b) d
    | es( d) b

    % 30
    | c( b) d
    | cis( d) r
    | R2.*2
    | e!4-.\f e-. r
    | a,-. a-. r
    | g2. ~
    | g4 r e'
    | dis( e g)
    | f2 f4

    % 40
    | e( f a)
    | g2 d'4
    | cis( d f)
    | g( f d)
    | f( e c)
    | d( e d)
    | e( f) a8( f)
    | e2 f8( d)
    | c4-. e,-. e-.
    | e-. e-. e-.

    % 50
    | e e c'
    | b2.
    | c4 r c'-.
    | g-. e-. c-.
    | g2 r4
    | b2.(
    | c4) r
  }

  % Trio

  \repeat volta 2 {
    r4
    | R2.*2
    | gis,2.(\p
    | a4) r r
    | R2.*2
    | a2.(
    | gis4) r
  }

  \repeat volta 2 {
    r4
    | R2.*2
    | g!2( g'8 e)
    | d4 r r
    | R2.*2
    | r4 r a\f
    | dis2.
    | e ~
    | e ~
    | e ~
    | e2\fermata r4
    | e2.\pp
    | R
    | e
    | R
    | cis4( e a)
    | b,( d fis)
    | cis2.(
    | b4) r r
    | e2. ~
    | e ~
    | e ~
    | e
    | a,4( e' a)
    | b,( d fis)
    | cis2( d4)
    | cis4 r r
    | R2.*2
    | gis2.(
    | a4) r r
    | R2.
    | bes2 a4( ~
    | a b! gis)
    | a r
  }
}

% End op76-n3-lys/3/iii-violin2.ily


% Begin op76-n3-lys/3/iii-viola.ily
% Movement III. Menuetto. Part: Viola. See score, page 10.
\version "2.18.0"
violaThirdMov =  \relative c' {
  \key c \major
  \clef alto

  \repeat volta 2 {
    r4
    | R2.
    | c4-.\f c-. r
    | f,-. f-. r
    | d2 d'4 ~
    | d c r
    | r r c
    | b( c e)
    | a,( b) g'-.
    | a( b a)

    % 10
    | b( c a)
    | d2 d,4
    | g-. b,-. b-.
    | b-. b-. b-.
    | b b b
    | c c a
    | d2 r4
    | R2.*2
    | \grace s8 c2.(

    % 20
    | b4) r
  }

  \repeat volta 2 {
    r4
    | R2.*3
    | r4 r c ~
    | c d es8( c)
    | g'2 b,4\p
    | c( b) r
    | r r b
    | c( b) r

    % 30
    | R2.
    | r4 r b
    | c( b) r
    | R2.
    | c4-.\f c-. r
    | f,-. f-. r
    | d2 d'4 ~
    | d c r
    | r r c
    | d2 r4

    % 40
    | r r d
    | e2 r4
    | r r f
    | e( f a)
    | d,( e g)
    | g,2 a'4
    | a,2 d,4
    | g2.
    | g4-. g-. g-.
    | g-. g-. g-.

    % 50
    | g g e'
    | f2 d4
    | g r r
    | R2.*2
    | \grace s8 f2.(
    | e4) r
  }

  % Trio

  \repeat volta 2 {
    r4
    | R2.*2
    | e,2.\p ~

    % 60
    | e4 r r
    | R2.*2
    | fis2.(
    | e4) r
  }

  \repeat volta 2 {
    r4
    | R2.*2
    | e2( a4)
    | a r r
    | R2.

    % 70
    | r4 r gis\f
    | e'2( c4)
    | a( b c8 a)
    | e'4 r r
    | R2.
    | e,2. ~
    | e2\fermata r4
    | cis'2.\pp
    | R2.
    | b

    % 80
    | R2.*5
    | r4 r e,-.
    | cis'2( a4)
    | e4-. r e-.
    | d'2( b4)
    | e,4-. r r
    | r r fis
    | e2(gis4)
    | a r r
    | R2.*2
    | e2. ~
    | e4 r r
    | R2.
    | f!2( fis4)
    | e2. ~
    | e4 r
  }
}

% End op76-n3-lys/3/iii-viola.ily


% Begin op76-n3-lys/3/iii-violoncello.ily
% Movement III. Menuetto. Part: Cello. See score, page 10.
\version "2.18.0"
celloThirdMov =  \relative c' {
  \key c \major
  \clef bass

  \repeat volta 2 {
    r4
    | R2.
    | c4-.\f c-. r
    | f,-. f-. r
    | b, b b
    | c2 r4
    | r r a'
    | gis( a c)
    | fis,( g!) b-.
    | c( b c)

    % 10
    | d( c a)
    | d2 d,4
    | g-. g-. g-.
    | g-. g-. g-.
    | g g g
    | g g g
    | g2 fis,16( g8.)
    | ais16( b8.) cis16( d8.) fis16( g8.)
    | b2 r4
    | d,2.(

    % 20
    | g4) r
  }

  \repeat volta 2 {
    r4
    | r r g
    | as( g) es
    | c'2 d,4
    | b'!2 c,4
    | as'2.
    | g2 r4
    | r r g,\p
    | fis( g) r
    | r r g

    % 30
    | fis( g) r
    | r r g
    | as( g) r
    | R2.
    | c'4-.\f c-. r
    | f,-. f-. r
    | b, b b
    | c2 c'4
    | b( c e)
    | g,2 d'4

    % 40
    | cis( d f)
    | a,2 r4
    | r r d
    | cis( d f)
    | b,( c!) e,
    | f( e f)
    | g( f d)
    | g2.
    | c,4-. c-. c-.
    | c-. c-. c-.

    % 50
    | c c c
    | c c c
    | c2 b16( c8.)
    | dis16( e8.) fis16( g8.) b16( c8.)
    | e2 r4 g,,2.(
    | c4) r
  }

  % Trio

  \repeat volta 2 {
    r4
    | R2.*2
    | e2.(\p

    % 60
    | a,4) r r
    | R2.*2
    | b2.(
    | e,4) r
  }

  \repeat volta 2 {
    r
    | R2.*2
    | cis'2.(
    | d2) r4
    | r r d,\f

    % 70
    | d'2.
    | c
    | f,
    | e ~
    | e ~
    | e ~
    | e2\fermata r4
    | a'2.\pp
    | R
    | gis

    % 80
    | R
    | a
    | d,
    | e ~
    | e4( d b)
    | a r r
    | R2.
    | gis4 r r
    | R2.
    | cis,2.(

    % 90
    | d
    | e)
    | a4 r r
    | R2.*2
    | e'2.(
    | a,4) r r
    | R2.
    | d2( dis4)
    | e2.(

    % 100
    | a,4) r
  }
}

% End op76-n3-lys/3/iii-violoncello.ily


\score {
  <<
    \new StaffGroup = "strings" <<
      \new Staff = violinI <<
        \set Staff.midiInstrument = #"violin"
        \set Staff.instrumentName = "Violino I."
        \set Staff.shortInstrumentName = "Vl.I"

        \timeIII
        \violinIThirdMov
        \new Voice = "markings" { \markingsIII }
      >>

      \new Staff = violinII <<
        \set Staff.midiInstrument = #"violin"
        \set Staff.instrumentName = "Violino II."
        \set Staff.shortInstrumentName = "Vl.II"

        \timeIII
        \violinIIThirdMov
      >>

      \new Staff = "viola" <<
        \set Staff.midiInstrument = #"cello"
        \set Staff.instrumentName = "Viola."
        \set Staff.shortInstrumentName = "Vla"

        \timeIII
        \violaThirdMov
      >>

      \new Staff = "cello" <<
        \set Staff.midiInstrument = #"cello"
        \set Staff.instrumentName = "Violoncello."
        \set Staff.shortInstrumentName = "Vc."

        \timeIII
        \celloThirdMov
      >>
    >>
  >>


% Begin op76-n3-lys/3/iii-midi.ily
\version "2.18.0"

  \midi {
    \tempo 4 = 180
    }



% End op76-n3-lys/3/iii-midi.ily


  \header {
    piece = \headerIII
  }

  \layout { }
}


% Begin op76-n3-lys/3/iv-violin1.ily
% Movement IV. Finale: Presto. Part: Violin I. See score, page 11.
\version "2.18.0"
violinIFourthMov =  \relative es' {
  \key c \minor
  \clef violin

  \noTupletBracket
  \tupletSpan 4

  \repeat volta 2 {
    <es c' g'>4-.\f r <d b' as'>-. r
    | <es c' g'>-. r r c''-.\p
    | b2( c4) d-.
    | es2( d4)-. r
    | c-.\f r <e,, c' bes'!>-. r
    | <f c' as'!>-. r r f'-.\p
    | e2( f4) g-.
    | as2( g4) c,-.
    | f2( es4) c-.

    % 10
    | des2( f4 as)
    | c,2( b)
    | <es, c' g'>4-.\f r <d b' as'>-. r
    | <es c' g'>-. r r8 g'[ es c]
    | \tuplet 3/2 { b as' g f es d c g' f es d c }
    | \tuplet 3/2 { b as' g f es d } c8( g' c bes!)
    | bes( as) as( g) g( f) f( es) 
    | es( d) d2 es8 c
    | \repeat unfold 2 { <d, b' g'>4-. r <es c' g'>-. r }

    % 20
    | <d b' g'>-. r r2
    | r r4 es'
    | d2( es4 f)
    | g2( f
    | es e)
    | f( g4 as)
    | bes2( as4 g)
    | << { f2( g4 es!) } { s4 \preTurnNatural s4^\turnNatural } >>
    | es2( d4) f-.\p
    | e2( f4 g)

    % 30
    | as2( g)
    | f2( g4 as)
    | bes2( as4) c-.\fz
    | d,2( es4) bes'-.
    | f2( g4) r
    | r2 r4 bes-.
    | f2( g4) r
    | r2 r4 es-.
    | d2( es4 f)
    | g2( f

    % 40
    | es des
    | c bes)
    | as( bes4 ces)
    | bes1 ~
    | bes2. as4 ~
    | as g2( f4)
    | \tuplet 3/2 { bes'8\f g f es d c bes as g f es d } \noTupletNum
    | \tuplet 3/2 { es( d es) g( fis g) bes( a bes) es( d es) }
    | \tuplet 3/2 { f b d c bes as g f e f g es } \tupletNum
    | d4-. \tuplet 3/2 { bes8( a bes) c( bes c) d( c d) } \noTupletNum

    % 50
    | \tuplet 3/2 { es-. c( b c) a-. f-. es-. f-. a-. c-. d-. es-. }
    | \tuplet 3/2 { f-. d( cis d) bes-. a-. bes-. c-. d-. es-. e-. f-. }
    | \tuplet 3/2 { g-. es( d es) f-. g-. as-. f( e f) g-. as-. }
    | \tuplet 3/2 { g( as g) c( d c) f, g a bes bes, d }
    | \tuplet 3/2 { es f g as f es d es f g fis g }
    | \tuplet 3/2 { c, d e f! g as bes, c d es f g }
    | \tuplet 3/2 { as as as g g g as as as g g g }
    | c4 r <f,, d'> r
    | <es es'> r r2
    | \tuplet 3/2 { f'8 g as g f es d c bes as g f }

    % 60
    | es4 r r2
    | \tuplet 3/2 { f'8 g as g f es d c bes as g f }
    | es4 r <bes' g'> r
    | <c as'> r <d, bes' as'> r
    | <es bes' g'> r <as c f> r
    | <bes, g' es'> r <bes f' d'> r
    | \tuplet 3/2 { es8 d es g fis g bes a bes g fis g }
    | \tuplet 3/2 { as! c bes as g f! es d f as f d }
    | \tuplet 3/2 { es d es g fis g bes a bes g fis g }
    | \tuplet 3/2 { as! ces bes as ges f es d f as f d }

    % 70
    | \tuplet 3/2 { es d es as f d es d es as f d }
    | es4-. r g-. r
  }

  \alternative {
    {| es4-. r r2}
    {| es4-. r r es'\f}
  }

  | d2( es4 f)
  | g r r f
  | es2( f4 g)
  | as2( c)
  | bes2. as8( g)
  | f2( ges4 es)

  % 80
  | es2( d4) bes-.\p
  | a2( bes4) f'-.
  | ges2( f4) bes,-.
  | a2( bes4) f'-.
  | ges2( f4) r
  | R1*4
  | r4 \tupletNum \tuplet 3/2 { as8\f bes as ges f es des c bes }

  % 90
  | as4( des c ges')
  | r bes,( a es')
  | f,( des' f,) f'-.
  | as2( g4) f8 d
  | g,4 \tuplet 3/2 { g'8 f g as g as bes as bes } \noTupletNum
  | c4 c,8 c' bes4 bes,8 bes'
  | as4 \tuplet 3/2 { as8 g as bes as bes c bes c }
  | f,4 bes2 as4
  | g \tuplet 3/2 { es8 d es f es f g f g }
  | as2 des

  % 100
  | c4 r r2
  | \tuplet 3/2 { des8 es f es des c bes as g f es des }
  | c4 r r2
  | \tuplet 3/2 { des'8 es f es des c bes as g f es des }
  | c4 r r2
  | \tuplet 3/2 { c8 des es des c bes as g as bes c des }
  | \tuplet 3/2 { c des es des c bes as bes c bes as g }
  | \tuplet 3/2 { f g as g f es d! es f es d c }
  | \tuplet 3/2 { bes( a bes) d( cis d) f e f as! g as }
  | \tuplet 3/2 { g fis g bes a bes es d es g fis g }

  % 110
  | \tuplet 3/2 { g, fis g b a b d cis d f! e f }
  | es!4 r r2
  | \tuplet 3/2 { es8 f g f es d c b c d c d }
  | \tuplet 3/2 { es f g f es d } c4 \tuplet 3/2 { c'8( d c) }
  | b4-. \tuplet 3/2 { bes8( c bes) } as!4-. \tuplet 3/2 { g8( as g) }
  | \tuplet 3/2 { f( g f) e( f g) } f4-. \tuplet 3/2 { bes8( c bes) }
  | a4-. \tuplet 3/2 { as8( bes as) } g4-. \tuplet 3/2 { f8( g f) }
  | \tuplet 3/2 { es( f es) d( es f) } es4-. \tuplet 3/2 { g8( as g) }
  | f4-. \tuplet 3/2 { es8( f es) } d4-. \tuplet 3/2 { c8( d c) }
  | b4-. d-. es-. f-.

  % 120
  | <es, c' g'>-. r <d b' as'>-. r
  | <es c' g'>-. r r c''-.\p
  | b2( c4) d-.
  | es2( d4)-. r
  | c-.\f r <e,, c' bes'!>-. r
  | <f c' as'>-. r r f'-.\p
  | e2( f4) g-.
  | as2( g4) c,-.
  | f2( es4) c-.
  | des2( f4 as)

  % 130
  | c,2( b)
  | r2 r4 c
  | des2( f4 as)
  | c,2( b)
  | r2 r4 c\pp
  | des2( f4 as)
  | bes,2( es4 ges)
  | as,4( des8 f) ges,4( c8 es)
  | \tuplet 3/2 { des8(\f c des) f( e f) as g as f( e f) }
  | \tuplet 3/2 { ges-. bes-. as-. ges f es! des c es ges es c }

  % 140
  | des4 r r as'
  | \grace { g32[( as bes] } as2) d,!
  | \tuplet 3/2 { es8( d es) ges( f ges) bes( a bes) ges( f ges) }
  | \tuplet 3/2 { as!-. ces-. bes-. as ges f es d f as f d }
  | es4 r r bes'
  | \grace { a32[( bes c] } bes2) e,
  | \tuplet 3/2 { f8( e f) as( g as) } c4 r
  | \tuplet 3/2 { c,8( b c) g'( fis g) } c4 r
  | \tuplet 3/2 { c,8( b c) g'( fis g) } c4 r
  | <f,! d'>4 r <es c'> r

  % 150
  | <d b'> r <es c'> r
  | <d b'> r <es c'> r
  | <d b'> r r\fermata \key c \major c4-.\p
  | b!2( c4 d)
  | e!2( d4) r
  | r2 r4 d-.
  | cis2( d4 e)
  | f2( e4) r
  | r2 r4 a-.\f
  | gis2( a4) f-.

  % 160
  | g!2( f4) a
  | b,2( c4) a'
  | b,2( c4) c'
  | b2( c4) g
  | d2( e4) r
  | r2 r4 g
  | d2( e4) r
  | r2 r4 c'
  | b2( c4 d)
  | e2( d

  % 170
  | c bes)
  | a( g)
  | f2.( g8 as)
  | g1 ~
  | g2. f4 ~
  | f e2( d4)
  | c r r2
  | \tuplet 3/2 { d8 e f e d c b a g f e d }
  | c4 r r2
  | \tuplet 3/2 { d''8 e f e d c b a g f e d }

  % 180
  | c4-. r <bes e>-. r
  | \tuplet 3/2 { f'8 f f f f f fis fis fis fis fis fis }
  | g4-. r <d, b'>-. r
  | <e c'> r r c''
  | b2( c4 d)
  | e r r c,
  | b2( c4 d)
  | e4-. r <e g>-. r
  | <c e>-. r <e, c'>4. <e c'>8
  | <e c'>4 r r2

  \bar "|."
}

% End op76-n3-lys/3/iv-violin1.ily


% Begin op76-n3-lys/3/iv-violin2.ily
% Movement IV. Finale: Presto. Part: Violin II. See score, page 11.
\version "2.18.0"
violinIIFourthMov =  \relative es' {
  \key c \minor
  \clef violin

  \noTupletBracket
  \tupletSpan 4

  \repeat volta 2 {
    <es c'>4-.\f r f'-. r
    | es-. r r c-.
    | d2( c4) g'-.
    | fis2( g4)-. r
    | <c, g'>-.\f r <c g'>-. r
    | <c as'>-. r r c-.\p
    | des2( c4) c-.
    | b2( c)
    | d!( c4) r

    % 10
    | des,1
    | es!2( f)
    | <es c'>4-.\f r f'-. r
    | es-. r r2
    | <d, b'>2( <es c'>4) g
    | <d b'>2 << { c'2 ~ } \\ { es,4 es\rest } >>
    | c1 ~ 
    | c 
    | <d b' g'>4-. r <es c' g'>-. r
    | <d b' g'>-. r <es c' g'>-. r

    % 20
    | <d b' g'>-. r r g
    | fis2( g4 a)
    | bes( as! g f!)
    | es( bes') as-. as-.
    | g1(
    | as2 bes4 c)
    | des2(\fz c4 bes)
    | as c2 c4
    | bes r r2
    | R1

    % 30
    | r4 f'2\p es4 ~
    | es d( e f)
    | g2( f4) as,!-.
    | \repeat unfold 2 { as8-. bes-. as-. bes-. g-. bes-. g-. bes-. }
    | \repeat unfold 3 { as bes as bes g bes g bes }
    | as bes as bes g4( as)
    | bes2( as)

    % 40
    | g4-. g( as bes)
    | c-. es,( f g)
    | as1( ~
    | as2 g4 f)
    | es( des c) f ~
    | f es2( d!4)
    | <es bes' g'>4-.\f r <as, d> r
    | <g es'>-. r r2
    | <f' c'>4-. r <f es'>-. r
    | <f d'>-. r r2

    % 50
    | a1\fz
    | as!\fz
    | g4-. r r2
    | r4 es'2 d4 ~
    | d c2 bes4 ~
    | bes as2 g4
    | \tuplet 3/2 { f8 f f g g g f f f g g g }
    | as4 r as r
    | \tuplet 3/2 { g'8 as bes as g f es d c bes as g } \noTupletNum
    | f4 r r2

    % 60
    | \tuplet 3/2 { g'8 as bes as g f es d c bes as g } \tupletNum
    | f2( g4 as)
    | bes r <es, es'> r
    | <es es'> r <bes' f'> r
    | <bes g'> r <as c f> r
    | <bes, g' es'> r <bes f' d'> r
    | bes2( des)
    | c( as)
    | g( des')
    | ces1

    % 70
    | bes4( ces bes ces)
    | bes-. r bes-. r
  }

  \alternative {
    {| g-. r r2}
    {| g4-. r r g'\f}
  }

  | f2( g4 as)
  | bes r r as
  | g2( as4 bes)
  | c2 as' ~
  | as g4 f8( es)
  | es2.( c4)

  % 80
  | c2( bes4) f-.\p
  | ges2( f4) bes-.
  | a2( bes4) f-.
  | ges2( f4) bes-.
  | a2( bes4) r
  | r \tuplet 3/2 { bes8\f c bes as! g! f es d c }
  | bes4( es d as')
  | g2( as4 bes)
  | c2( bes4 g)
  | as( es f ges)

  % 90
  | as2( ges
  | f es)
  | des( c4) c'-.
  | b2( c4 d!)
  | es2( d)
  | c( d4 e)
  | f2( es) ~
  | es4 \tuplet 3/2 { d8 c d es d es f es f }
  | bes,4 r r es ~
  | es as bes es,8. bes'16

  % 100
  | \tuplet 3/2 { c8 des es des c bes as g f es des c } \noTupletNum
  | bes4 r r2
  | \tuplet 3/2 { c'8 des es des c bes as g f es des c }
  | bes4 r r es,
  | \tuplet 3/2 { c'8 des es des c bes as g as bes c des }
  | c4 r r2
  | \tuplet 3/2 { c8 des es des c bes as bes c bes as g }
  | \tuplet 3/2 { f g as g f es d! es f es d c }
  | bes4 f''2\fz f,4
  | g g'2\fz es,4

  % 110
  | d d''2\fz d,4
  | \tuplet 3/2 { es8 f g f es d c b c d c d }
  | es4 r r2
  | r2 r4 \tuplet 3/2 { es,8( d es) }
  | f4-. \tuplet 3/2 { g8( f g) } as4-. bes-.
  | as-. bes-. as-. \tuplet 3/2 { d,8( c d) }
  | es4-. \tuplet 3/2 { f8( es f) } g4-. as-.
  | g-. as-. g-. \tuplet 3/2 { es'8( f es) }
  | d4-. \tuplet 3/2 { c8( d c) } \tupletNum b4-. fis-.
  | g-. b-. c-. d-.

  % 120
  | es-. r f-. r
  | es-. r r c-.\p
  | d2( c4) g'-.
  | fis2( g4)-. r
  | <c, g'>-.\f r <c g'>-. r
  | <c as'>-. r r c-.\p
  | des2( c4) c-.
  | b2( c)
  | d!2( c4) r
  | des,1(

  % 130
  | es!2 f)
  | R1
  | des1(
  | es2 f)
  | R1
  | des\pp ~
  | des2 ges(
  | f es)
  | <as, f'>1\f
  | <c es>2.\fz as4

  % 140
  | \tuplet 3/2 { des8( c des) f( e f) 
  as( g as) es( f es) } \noTupletNum
  | \tuplet 3/2 { d!-. es-. f-. f ges as as bes ces ces bes as }
  | ges4 ges2 ges4
  | <d! f>2.\fz bes4
  | \tuplet 3/2 { es8( d es) ges( f ges) bes( a bes) f( g f) }
  | \tuplet 3/2 { e-. f-. g-. g as! bes bes c des des c bes }
  | as4 r \tuplet 3/2 { f8( e f) as( g a) }
  | c4 r \tuplet 3/2 { c,8( b c) g'( fis g) }
  | c4 r \tuplet 3/2 { c,8( b c) g'( fis g) } \tupletNum
  | g,4 r fis'' r

  % 150
  | g r fis r
  | g r fis r
  | g r r\fermata \key c \major g,-.\p
  | g1 ~
  | g4( fis g) r
  | r2 r4 a-.
  | a1 ~
  | a4( gis a) r
  | r2 r4 f'-.\f
  | e2( f4) a,-.

  % 160
  | bes2( a4) r
  | f2( e!4) r
  | f2( e8)-. g-. e-. g-.
  | f-. g-. f-. g-. e-. g-. e-. g-.
  | f-. g-. f-. g-. e-. g-. e-. g-.
  | f g f g e g e g
  | f g f g e g e g
  | f g f g e c' e g
  | f g f g e4( f)
  | g2( f)

  % 170
  | e4-. e( f g)
  | a-. c,( d e)
  | f1 ~
  | f2 e4( d)
  | c( bes a) d ~
  | d c2( b4)
  | \tuplet 3/2 { e8 f g f e d c b a g f e }
  | d4 r r2
  | \tuplet 3/2 {e'8 f g f e d c b a g f e }
  | d2( e4 f)

  % 180
  | g-. r c-. r
  | \repeat unfold 4 { \tuplet 3/2 { c8 c c } }
  | e4-. r <f, d'>-. r
  | <e c'> r r e'
  | f2( e4 b')
  | c r r g,
  | as2( g4 f)
  | e-. r <e c'>-. r
  | <c' e>-. r <e, c'>4. <e c'>8
  | <e c'>4 r r2

  \bar "|."
}

% End op76-n3-lys/3/iv-violin2.ily


% Begin op76-n3-lys/3/iv-viola.ily
% Movement IV. Finale: Presto. Part: Viola. See score, page 11.
\version "2.18.0"
violaFourthMov =  \relative es' {
  \key c \minor
  \clef alto

  \noTupletBracket
  \tupletSpan 4

  \repeat volta 2 {
    <es c'>4-.\f r <d b'>-. r
    | <es c'>-. r r g-.\p
    | as2( g4) b-.
    | c2( b4)-. r
    | c-.\f r g-. r
    | f-. r r as-.\p
    | bes2( as4) e-.
    | f2( es!)
    | b2( c4) g-.

    % 10
    | as1
    | c2( d!)
    | <g, es'>4-.\f r <d' b'>-. r
    | <es c'>-. r r2
    | f2( es)
    | f( es4) e(
    | f g as g)
    | f2( fis)
    | \repeat unfold 2 { \tuplet 3/2 { g,8 b d g fis g g, c es g fis g } }

    % 20
    | g,4 r r2
    | R1
    | r2 r4 c
    | bes2( c4 d)
    | es2( des)
    | c2( bes4 as)
    | g2(\fz as4 bes)
    | c2. f4
    | f2. as4-.\p
    | g2( as4 e)

    % 30
    | f( d es! g)
    | bes( as g f)
    | e2 f ~
    | f es!4 es,
    | d2( es4) bes''-.
    | f2( g4) es,
    | d2( es4) bes''-.
    | f2( g4) r
    | r2 r4 c,
    | bes2( c4 d)

    % 40
    | es-. es( f g)
    | as-. c,( d e)
    | f1( ~
    | f2 es!4 d)
    | es2.( c4
    | bes2. as4)
    | <es g>-.\f r as-. r
    | bes-. r r2
    | es4-. r c'-. r
    | bes-. d,-. es-. f-.

    % 50
    | <c es>1\fz
    | d\fz
    | es4-. r f-. r
    | g-. r r2
    | R1*2
    | \repeat unfold 4 { \tuplet 3/2 { bes,8 bes bes } }
    | as4 r bes r
    | es, r r es'
    | d2( es4 f)

    % 60
    | g r r es
    | d2( es4 f)
    | g r des, r
    | c r d! r
    | es r as r
    | bes r bes r
    | g2.( bes4)
    | as2( f)
    | g2.( bes4)
    | as2( f)

    % 70
    | g4( f g f)
    | g-. r bes-. r
  }

  \alternative {
    {| bes4-. r r2}
    {| bes4-. r r2}
  }

  | r2 r4 c\f
  | bes2( c4 d)
  | es r r des
  | \stemUp c( bes as g) \stemNeutral
  | f f'( g as8 bes)
  | c1 

  % 80
  | f,2. d4-.\p
  | es2( d4) r
  | r2 r4 d-.
  | es2( d4) r
  | R1*3
  | r4 \tuplet 3/2 { es8\f f es des c bes as g f }
  | es4( as g des')
  | c2( des4 es)

  % 90
  | f2( es
  | des c)
  | bes( as4) r
  | r2 r4 f'-.
  | es2( f4 g)
  | as2( g)
  | f( g4 as)
  | bes r r bes, ~
  | bes \tuplet 3/2 { g'8 f g as g as bes as bes }
  | c4 es,2 es4

  % 100
  | <c es> <c es>2 <as as'>4
  | <bes g'>2( as'4 bes)
  | c <c, es>2 <as as'>4
  | <bes g'>2( as'4 bes)
  | <es, c'> g as \tuplet 3/2 { des,8 c bes }
  | c4 g' as \noTupletNum \tuplet 3/2 { des,8 c bes }
  | \tuplet 3/2 { c des es des c bes as bes c bes as g }
  | \tuplet 3/2 { f g as g f es d! es f g as a }
  | bes4 as'!2\fz d,4
  | es es'2\fz bes,4

  % 110
  | g f'2\fz g4 ~
  | g b c \tuplet 3/2 { <f, b>8 <f b> <f b> }
  | <es c'>4 b' c \tuplet 3/2 { <f, b>8 <f b> <f b> }
  | <es c'>4 b' c \tuplet 3/2 { c,8( b c) }
  | d4-. \tuplet 3/2 { e8( d e) } f4-. e-.
  | f-. \tuplet 3/2 { g8( f e) } f4-. \tuplet 3/2 { bes,8( a bes) }
  | c4-. \tuplet 3/2 { d8( c d) } es!4-. d-.
  | es-. \tuplet 3/2 { f8( es d) } es4-. r
  | r2 r4 \tuplet 3/2 { es8( f es) } \tupletNum
  | d4-. g,-. g'-. g-.

  % 120
  | <es c'>4-. r <d b'>-. r
  | <es c'>-. r r g-.\p
  | as2( g4) b-.
  | c2( b4)-. r
  | c-.\f r g-. r
  | f-. r r as-.\p
  | bes2( as4) e-.
  | f2( es!)
  | b( c4) g-.
  | as1(

  % 130
  | g2 d')
  | R1
  | as1(
  | g2 d')
  | R1
  | as(\pp
  | bes
  | des2 c)
  | des1\f
  | ges,\fz

  % 140
  | f2( es)
  | f4 \tuplet 3/2 { d'!8 es-. f-. f ges as as ges f } \noTupletNum
  | es4 bes2 bes4
  | as ces2\fz f,4
  | ges2( f)
  | g!4 \tuplet 3/2 { e'8-. f-. g-. g as bes bes as g }
  | <c, as'>1
  | <c g'> ~
  | <c g'>
  | b4 r c r

  % 150
  | \repeat unfold 2 { \tuplet 3/2 { g8 b d g fis g g, c es g fis g } }
  | g,4 r r\fermata \key c \major e'-.\p
  | f2( e4 f)
  | e( c' b) r
  | r2 r4 f-.
  | g2( f4 g)
  | f( d' cis) r
  | R1
  | r2 r4 f,-.\f

  % 160
  | e2( f4) r
  | d2( e4) r
  | d2( e4) r
  | r2 r4 c'
  | b2( c4) c,
  | d2( e4) c'
  | b2( c4) c,
  | d2( e4) r
  | r2 r4 a
  | g2( a4 b)
  | c-. c( d e)
  | f-. a,( b cis)
  | d1 ~
  | d2 c!4( b)
  | c2. a4
  | g2. f4
  | e r r c'
  | b2( c4 d)
  | e r r c
  | b2( c4 d)
  | e-. r c-. r
  | \tuplet 3/2 { f,8 f f f f f es es es c c c }
  | c4-. r g-. r
  | c r r g'
  | as2( g4 f)
  | e r r e
  | f2( e4 b')
  | c-. r <g, e'>-. r
  | <g e'>-. r <g e'>4. <g e'>8
  | <g e'>4 r r2

  \bar "|."
}

% End op76-n3-lys/3/iv-viola.ily


% Begin op76-n3-lys/3/iv-violoncello.ily
% Movement IV. Finale: Presto. Part: Cello. See score, page 11.
\version "2.18.0"
celloFourthMov =  \relative c, {
  \key c \minor
  \clef bass

  \noTupletBracket
  \tupletSpan 4

  \repeat volta 2 {
    <c c'>4-.\f r <c c'>-. r
    | <c c'>-. r r es''-.\p
    | f2( es4) r
    | R1
    | es,4-.\f r e-. r
    | f r r2
    | R1*2
    | r2 r4 es-.\p
    | f1

    % 10
    | g
    | \repeat unfold 2 { \tuplet 3/2 { c,,8\f es g c b c } } \noTupletNum
    | \tuplet 3/2 { c,8 es f g a b } c4 r
    | c'1 ~
    | c2. r4
    | R1*3
    | \tuplet 3/2 { g,8 b d g fis g g, c es g fis g }

    % 20
    | g,4 r r2
    | R1
    | r2 r4 as'
    | g2( as4 bes)
    | c2( bes)
    | as( g4 f)
    | e2(\fz f4 g)
    | as!2( a)
    | bes1 ~
    | bes\p ~

    % 30
    | bes ~
    | bes ~
    | bes ~
    | bes2( es,4) r
    | r2 r4 es,
    | d2( es4) r
    | r2 r4 es
    | d2( es4) r
    | r2 r4 as'
    | g2( as4 bes)

    % 40
    | c2( bes
    | as g)
    | f4 r r es,
    | d2( es4 f)
    | g2( as)
    | bes bes'
    | es,4-.\f r f-. r
    | g-. r r2
    | as,4-. r a-. r
    | bes-. r r2

    % 50
    | bes1\fz
    | bes\fz
    | es4-. r es-. r 
    | es-. r r2
    | R1*2
    | \tuplet 3/2 { d8 d d es es es d d d es es es }
    | as,4 r bes r
    | es,1 ~
    | <es as> ~

    % 60
    | <es g> ~
    | <es as>
    | \tuplet 3/2 { des'8 es f es des c bes as g f es des } \noTupletNum
    | \tuplet 3/2 { c es as c b c d, f bes d! d d }
    | \tuplet 3/2 { es, g bes es es es as, c f as as as }
    | \tuplet 3/2 { bes, es g bes bes bes bes, d f bes bes bes } \tupletNum
    | es,1 ~
    | es
    | es, ~
    | es ~

    % 70
    | es ~
    | es4-. r es-. r
  }

  \alternative {
    { | es4-. r r2 }
    { | es4-. r r2 }
  }

  | r2 r4 as'\f
  | g2( as4 bes)
  | c r r bes
  | as( g f es)
  | d( d' es es,)
  | as2( a)
  | bes1
  | r2 r4 d,,\p
  | es2( d4) r
  | r2 r4 d-.
  | es2( d4) es'\f
  | d2( es4 f)
  | g2( f4) bes,
  | es,2( f4 g)
  | as2( es'4) r
  | R1*3
  | r2 r4 as,-.
  | g2( a4 b)
  | c2 r
  | R1*2
  | r4 \tuplet 3/2 { bes!8 a bes c bes c d c d }
  | es4 es,8 es' des4 des,8 des'
  | c4 c,8 c' g4 g'8 g,
  | as1 ~
  | as ~
  | as ~
  | as ~
  | as4 r r \tuplet 3/2 { <g es'>8 <g es'> <g es'> } \noTupletNum
  | <as es'>4 r r \tuplet 3/2 { <g es'>8 <g es'> <g es'> }
  | <as es'>4 r \tuplet 3/2 { as8 bes c bes as g }
  | \tuplet 3/2 { f g as g f es d! es f g as a }
  | \repeat unfold 8 { \tuplet 3/2 { bes8 bes bes } }
  | \repeat unfold 4 { \tuplet 3/2 { b8 b b } }
  | c4 r r \tuplet 3/2 { g'8 g g }
  | c,4 r r \tuplet 3/2 { g'8 g g }
  | c,4 r r2
  | r r4 c-.
  | f-. c-. f-. r
  | r2 r4 bes,-.
  | es-. bes-. es-. g,(
  | g') g,( g') g,(
  | g') \tuplet 3/2 { f,8( g f es f es d es d) }
  | <c c'>4-. r <c c'>-. r
  | <c c'>-. r r es''-.
  | f2( es4) r
  | r1
  | es,4-.\f r e-. r
  | f-. r r2
  | R1*2
  | r2 r4 es-.\p
  | f1(
  | g)
  | R1
  | f(
  | g)
  | R1
  | f,(\pp
  | ges
  | as)
  | des,\f
  | des\fz
  | des'2( ces)
  | bes1
  | es,
  | es\fz
  | es'2( des)
  | c1
  | f,4 \tuplet 3/2 { f'8( e f) } f,4-. f'-.
  | e,4 \tuplet 3/2 { e'8( d! e) } e,4-. e'-.
  | es,!4 \tuplet 3/2 { es'!8( d! es) } es,4-. es'-.
  | \tuplet 3/2 { b8 d g g fis g c, es g g fis g }
  | g,4 r r2
  | \tuplet 3/2 { g8 b d g fis g g, c es g fis g }
  | g,4 r r\fermata \key c \major c'-.\p
  | d2( c4 b)
  | c2( g4) r
  | r2 r4 d'-.
  | e2( d4 cis)
  | d2( a4) r
  | R1
  | r2 r4 d-.\f
  | cis2( d4) r
  | g,2( c4) r
  | g2( c4) r
  | R1
  | r2 r4 c,
  | b2( c4) r
  | r2 r4 c
  | b2( c4) r
  | r2 \clef tenor r4 f'
  | e2( f4 g)
  | a2( g
  | f e)
  | d4 r r \clef bass c,
  | \stemUp b2( c4 d) \stemNeutral
  | e2 f
  | g g,
  | c1(
  | <c f>
  | <c e>
  | <c f>)
  | \tuplet 3/2 { bes'8 c d c bes a g f e d c bes }
  | \tuplet 3/2 { a a a a a a as as as as as as }
  | g4-. r g-. r
  | \tuplet 3/2 { c,8 e g c b c c, e g c b c }
  | \tuplet 3/2 { c, f as c b c c, c' c c, c' c }
  | \tuplet 3/2 { c, e g c b c c, e g c b c }
  | \tuplet 3/2 { c, f as c b c c, c' c c, c' c }
  | c,4 r <c c'>-. r
  | <c c'>-. r <c c'>4. <c c'>8
  | <c c'>4 r r2

  \bar "|."
}

% End op76-n3-lys/3/iv-violoncello.ily


\score {
  <<
    \new StaffGroup = "strings" <<

      \new Staff = violinI <<
        \set Staff.midiInstrument = #"violin"
        \set Staff.instrumentName = "Violino I."
        \set Staff.shortInstrumentName = "Vl.I"

        \timeIV
        \violinIFourthMov	
        \new Voice = "markings" { \markingsIV }
      >>

      \new Staff = violinII <<
        \set Staff.midiInstrument = #"violin"
        \set Staff.instrumentName = "Violino II."
        \set Staff.shortInstrumentName = "Vl.II"

        \timeIV
        \violinIIFourthMov
      >>

      \new Staff = "viola" <<
        \set Staff.midiInstrument = #"cello"
        \set Staff.instrumentName = "Viola."
        \set Staff.shortInstrumentName = "Vla"

        \timeIV
        \violaFourthMov
      >>

      \new Staff = "cello" <<
        \set Staff.midiInstrument = #"cello"
        \set Staff.instrumentName = "Violoncello."
        \set Staff.shortInstrumentName = "Vc."

        \timeIV
        \celloFourthMov
      >>
    >>
  >>


% Begin op76-n3-lys/3/iv-midi.ily
\version "2.18.0"

  \midi {
    \tempo 4 = 192
    }



% End op76-n3-lys/3/iv-midi.ily


  \header {
    piece = \headerIV
  }

  \layout { }
}
