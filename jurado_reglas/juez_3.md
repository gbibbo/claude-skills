# Texto X

\begin{abstract}
Voice activity detection (VAD) is the front end of speech systems in homes, where the live speech of the people present can mix with speech from a television (TV). When an off-the-shelf detector fails there, a single metric cannot distinguish uninformative scores from a miscalibrated threshold or a response to TV speech labelled negative. On a public benchmark from one home, none of eight such detectors clearly exceeded the F1 of the all-positive baseline. We reanalyze its per-clip decisions, using the separate annotation of live speech and TV audio to isolate each cause. Between live-speech clips and clips with neither speech nor TV audio, four AudioSet taggers reach an AUROC of at least 0.93. At the default threshold, three detectors lose up to 19 points of balanced accuracy, which a threshold cross-validated across sessions recovers. Most remaining false alarms fall on TV clips without live speech, which no detector separates from live-speech clips with an AUROC above 0.71. Measuring each cause where it alone acts thus identifies the remedy a detector needs.
\end{abstract}

\begin{keywords}
Voice activity detection, audio tagging, domestic audio, threshold calibration, evaluation
\end{keywords}

\section{Introduction}
\label{sec:intro}

Voice activity detection (VAD) marks the parts of an audio stream that contain speech, so that later stages such as speech recognition process only those parts~\cite{dinkel2021vad}. Homes are a challenging environment for it, because speech overlaps with household sounds and a television (TV) adds speech from people who are not in the room~\cite{foster2015chimehome}. For a voice assistant, TV speech is interference that must be rejected~\cite{ding2020personalvad,mallidi2018device,papayiannis2018media}, while other applications may count it as speech. Whether TV speech belongs to the positive class is therefore set by the evaluation protocol, a choice we call the \emph{target definition}.

Three kinds of off-the-shelf models can serve as speech detectors without training on the target domain. VADs such as WebRTC VAD~\cite{wiseman_pywebrtcvad} and Silero VAD~\cite{silero2024vad} output speech decisions or probabilities directly, a recognizer such as Whisper~\cite{radford2023whisper} detects speech wherever it transcribes, and audio taggers trained on AudioSet~\cite{gemmeke2017audioset,kong2020panns,singh2023epanns,gong2021ast,koutini2022passt} include speech among their classes. A public benchmark~\todo{cita del benchmark} evaluated eight such detectors on CHiME-Home~\cite{foster2015chimehome}, recordings of a family living room with a TV, once with TV speech labelled negative and once labelled positive. With either target definition, none exceeded the F1 of the all-positive baseline, which classifies every clip as speech, by more than 0.055. This figure is largely uninformative about the detectors. Depending on the definition, 67.5 or 94.5\% of the clips are positive, so the baseline already reaches an F1 of 0.806 or 0.972, and Lipton et al.\ proved that an uninformative classifier maximizes F1 by classifying every instance as positive~\cite{lipton2014optimal}.

A near-trivial F1 also does not reveal why a detector errs. Whether a clip-level decision is an error depends on three elements, the detector's score for the clip, the threshold that turns the score into a decision, and the target definition that sets the label it is compared with. Each element is a potential cause of error with its own remedy. If the scores do not rank speech above other sounds, a lack of \emph{discriminability}, the detector must be replaced or adapted with in-domain data. If they rank it correctly but the threshold does not match their distribution, a problem of \emph{threshold calibration}, recalibrating the threshold suffices. If the detector responds to TV speech that the label counts as negative, an effect of the \emph{target definition}, it needs information about the source of the speech, or source information. The third cause belongs to the evaluation rather than to the detector. The benchmark's F1 conflates all three, and its area under the ROC curve (AUROC) under each definition confounds discriminability with the response to TV speech.

CHiME-Home makes the three causes separable, because it annotates the speech of the people present, which we call \emph{live speech}, apart from TV audio. Its clips fall into three groups, 1314 \emph{live-speech clips} (with or without TV audio), 525 \emph{TV clips} (TV audio without live speech) and 107 \emph{background clips} (neither). Live-speech and background clips carry the same label under both target definitions, which differ only on the TV clips. The AUROC between live-speech and background clips is thus invariant to the threshold and to the target definition, and measures discriminability alone. Threshold calibration concerns every clip, and its effect is the balanced accuracy (BA) that the default threshold of 0.5 loses relative to the threshold that maximizes BA on the evaluated clips, the \emph{oracle threshold}. The errors on TV clips measure the effect of the target definition.

We reanalyze the per-clip decisions that the benchmark stored, without running the detectors again. The groups and the analysis were defined after its aggregate results were known, so the study is exploratory. Since the oracle threshold is tuned on the clips it is scored on, it serves only as a ceiling, and a threshold selected on the other recording sessions of the same home gives the BA that a deployment could reach. Confidence intervals come from a bootstrap over continuous recording segments, because clips from the same recording are correlated. The analysis answers three research questions, one per cause.

\noindent\textbf{RQ1 (Discriminability).} Do the scores of each detector rank live-speech clips above background clips? A high AUROC would show that the scores carry discriminative information about live speech and that the errors arise elsewhere, and a low one that the detector needs replacement.

\noindent\textbf{RQ2 (Threshold calibration).} How much BA does the default threshold of 0.5 lose relative to the oracle threshold, and how much of that loss does a threshold selected on the other sessions recover, without labels from the evaluated session?

\noindent\textbf{RQ3 (Target definition).} With TV speech labelled negative, what share of the false alarms falls on TV clips, and does any detector rank live-speech clips above TV clips? A low AUROC between these two groups would show that the scores respond to speech regardless of its source.

\section{Related work}
\label{sec:related}

\textbf{Discriminability (RQ1).} AudioSet taggers learn speech together with the other AudioSet classes, and their authors evaluated them by mean average precision over all classes, which does not isolate speech~\cite{kong2020panns,singh2023epanns,gong2021ast,koutini2022passt}. Dinkel et al.~\cite{dinkel2021vad} trained a VAD on the clip-level labels of AudioSet, with a tagger as teacher, and evaluated it on real recordings, which suggests that tagger outputs carry information about speech outside AudioSet. For recognizers, Koenecke et al.~\cite{koenecke2024careless} found hallucinated text in about 1\% of Whisper transcriptions, more often for speakers with long pauses, so a Whisper-based detector could raise false alarms on audio without speech. RQ1 measures whether these detectors rank live speech above household background in a home.

\textbf{Threshold calibration (RQ2).} The documentation of Silero VAD recommends a threshold of 0.5~\cite{silero2024vad}, which we also adopt as the default for the taggers. A threshold suited to one class distribution need not suit another, and Saerens et al.~\cite{saerens2002adjusting} corrected the outputs of a classifier for new class proportions, which they re-estimated without labels. We instead select the threshold on other sessions of the same home, which requires in-domain labels but no model of the class proportions. RQ2 measures what the default threshold costs and how much such a threshold recovers.

\textbf{Target definition (RQ3).} Several works build detectors that reject TV speech. Ding et al.~\cite{ding2020personalvad} conditioned a VAD on the embedding of an enrolled speaker, motivated by TV audio that falsely triggers speech recognizers. Mallidi et al.~\cite{mallidi2018device} separated device-directed utterances from background speech, which in a living room includes TV speech. Papayiannis et al.~\cite{papayiannis2018media} detected media sound, such as a TV that is on, with an F1 of 0.71 on 311\,h of home recordings, so that media audio is not taken as a user command. None of these works evaluates off-the-shelf detectors on clips annotated separately for live speech and TV audio, and the benchmark that did reported, for each definition, figures that confound discriminability with the response to TV speech. RQ3 measures that response on its own.

\section{Method}
\label{sec:method}

\subsection{Approach}

Each question needs a measure that responds to its cause alone. RQ1 uses the AUROC between live-speech and background clips, \auc{L/B}. For RQ2, BA replaces F1, because the all-positive baseline scores 50\% BA under both definitions. BA is computed at the default threshold, at the oracle threshold and at a \emph{cross-validated threshold}, selected for the clips of each session by maximizing BA on the other six sessions. For RQ3, the \emph{positive rate}, the percentage of clips that a detector classifies as speech, is computed in each group, together with the AUROC between live-speech and TV clips, \auc{L/TV}, and between TV and background clips, \auc{TV/B}.

\subsection{Data and detectors}

CHiME-Home~\cite{foster2015chimehome} was recorded in the living room of a family of two adults and two children. We use the 1946 clips of 4\,s at 16\,kHz on which at least two of three annotators agreed on every label. They come from seven recording sessions, divided into 58 continuous segments. The annotation marks child, adult male and adult female speech, which together form live speech, and a source ``video game or TV''. Since this source is marked whether or not it carries speech, the definition with TV speech labelled positive in fact labels every TV clip positive.

The eight detectors run as the benchmark configured them. WebRTC VAD~\cite{wiseman_pywebrtcvad} is a likelihood-ratio test on Gaussian mixtures of speech and noise in six bands, run in its most aggressive mode with one decision every 10\,ms. Silero VAD~\cite{silero2024vad} is a network of about 2\,MB that outputs a speech probability every 32\,ms. Whisper tiny and Whisper small~\cite{radford2023whisper} (39\,M and 244\,M parameters) count as speech every frame inside a region they transcribe. The four AudioSet taggers are PANNs in its CNN14 variant with frame-wise outputs (81\,M)~\cite{kong2020panns,kong2020zenodo}, E-PANNs, a pruned CNN14 with a single clip-level output (24\,M)~\cite{singh2023epanns}, and AST and PaSST (87\,M each)~\cite{gong2021ast,koutini2022passt}, also with clip-level outputs. The speech score of a tagger is its maximum probability over the ten speech and singing classes of AudioSet. Frame-wise scores and decisions are aggregated by their maximum over the clip, so a clip is classified as speech if any of its frames is.

\subsection{Thresholds, metrics and intervals}
\label{sec:measures}

The benchmark stored the decision of each detector on each clip at 21 thresholds, from 0 to 1 in steps of 0.05. The AUROC is the trapezoidal area under the ROC curve through these 21 operating points. WebRTC VAD and the two Whisper models, the \emph{hard-decision detectors}, output only decisions. Each has a single operating point, so its AUROC between two groups equals its BA between them.

Two steps of the benchmark pipeline rescale the scores, and we keep them because only the stored decisions are available. For Silero VAD, the pipeline applies a logistic function to an output that is already a probability, which maps [0, 1] to [0.50, 0.73]. The map is monotonic and preserves the order of the clips, but it leaves every score at or above the default threshold and only four of the 21 thresholds, 0.55 to 0.70, inside the range. For AST, it normalizes the 527 logits with a softmax, although AST was trained with an independent sigmoid per class. Co-occurring classes then compete for probability, which lowers the speech score when several classes are active and can change the order of the clips. Our results describe these two detectors as they run in this pipeline, not as published.

Unless stated otherwise, BA, the oracle threshold and false alarms refer to the definition with TV speech labelled negative. The 95\% confidence intervals come from a cluster bootstrap with 2000 resamples of the 58 segments, which re-selects the oracle and cross-validated thresholds in every resample. Code is available at~\todo{enlace anónimo}.

\section{Results}
\label{sec:results}

\subsection{Discriminability (RQ1)}

If the scores of a detector carried no information about live speech, its \auc{L/B} would be near 0.5. The four taggers range from 0.934 for E-PANNs to 0.985 [0.976, 0.992] for PaSST (Table~\ref{tab:main}). At their oracle thresholds they detect 83 to 90\% of the live-speech clips with at most 3\% false alarms on background clips. Silero VAD reaches 0.801 [0.746, 0.849], which probably underestimates its discriminability, because only four thresholds fall inside the range of its rescaled scores and a trapezoidal area through so few points lies below a concave ROC curve.

\begin{table}[t]
\caption{The taggers discriminate live-speech clips well from background clips (\auc{L/B}) but poorly from TV clips (\auc{L/TV}), and two of them lose up to 19 points of BA at the default threshold of 0.5, which the cross-validated (CV) threshold recovers. BA (\%) is computed with TV speech labelled negative, except in the last column, which gives the BA at the oracle threshold with TV speech labelled positive. Oracle, threshold that maximizes BA on the evaluated clips. CV, threshold that maximizes BA on the other six sessions. $^\dagger$Hard-decision detector, whose BA does not depend on the threshold. $^\ddagger$Scores rescaled by the benchmark pipeline (Sec.~\ref{sec:measures}).}
\label{tab:main}
\centering
\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{lcccccc}
\toprule
 & RQ1 & \multicolumn{3}{c}{RQ2} & \multicolumn{2}{c}{RQ3} \\
\cmidrule(lr){2-2}\cmidrule(lr){3-5}\cmidrule(lr){6-7}
 & AUROC & \multicolumn{3}{c}{BA at threshold} & AUROC & BA, TV \\
Detector & L/B & 0.5 & CV & Oracle & L/TV & positive \\
\midrule
\csname @@input\endcsname figs/tabla.tex
\bottomrule
\end{tabular}
\end{table}

The hard-decision detectors reach 0.628 to 0.773, and their errors have different origins. WebRTC VAD raises false alarms on 42\% of the background clips. Since a clip is classified as speech if any of its 400 frames is, a per-frame false-alarm rate of 0.14\% would produce that rate with independent frames, and a decision rule that requires several speech frames would probably reduce it. The two Whisper models miss 43\% of the live-speech clips. We conjecture that these clips contain short, distant or children's speech that Whisper does not transcribe, which listening to them would test. Whisper small also raises false alarms on 19\% of the background clips, against 3\% for Whisper tiny, possibly from the hallucinated text that Koenecke et al.\ reported~\cite{koenecke2024careless}.

So, for RQ1, the scores of the taggers carry the information needed to separate live speech, and a lack of discriminability explains little of their errors. The hard-decision detectors separate poorly and have no threshold to adjust, so their remedy is another detector or another aggregation rule. What lowers the BA of the taggers must then be the threshold or the target definition.

\subsection{Threshold calibration (RQ2)}

If the default threshold were well calibrated, BA at 0.5 would be close to BA at the oracle threshold. It is for PANNs, which loses less than one point (71.1 against 71.9\%), and nearly so for PaSST, which loses 4.8. E-PANNs loses 19.2 points and AST 18.0 (56.9 against 74.9\%), because at 0.5 they detect only 36 and 39\% of the live-speech clips. Silero VAD loses 12.0 points, because at 0.5 it classifies every clip as speech and stays at 50.0\%, chance level.

The causes differ. For Silero VAD and AST, the loss stems from the rescaling steps of Sec.~\ref{sec:measures}. No Silero VAD score reaches 0.75, as the map to [0.50, 0.73] predicts, and the oracle threshold of AST drops to 0.15, consistent with a softmax that spreads probability across simultaneous classes. E-PANNs undergoes no such step, yet its oracle threshold is 0.05, the lowest above zero, against 0.80 for PANNs, which aggregates frame-wise scores by their maximum. We conjecture that the single clip-level output of E-PANNs gives low scores to clips with brief speech, which frame-wise scores would test.

Without labels from the evaluated session, the cross-validated threshold brings AST to 74.4\% and E-PANNs to 74.3\%, gains of 17.5 [12.1, 23.0] and 19.2 [14.8, 22.9] points over the default threshold that leave both within half a point of the oracle. For Silero VAD the gain is 12.0 points, with an interval of [$-$3.8, 20.0] that includes zero, because only four thresholds fall inside its range. For PANNs and PaSST, which lose little at 0.5, it brings no reliable gain.

So, for RQ2, the default threshold costs E-PANNs, AST and Silero VAD 12 to 19 points of BA, and a threshold selected on other sessions of the same home recovers the loss for E-PANNs and AST. Even at the oracle threshold, the taggers reach only 72 to 75\% BA with TV speech labelled negative, against 87 to 91\% with TV speech labelled positive. Since the two definitions differ only on the 525 TV clips, the gap arises there.

\subsection{Target definition (RQ3)}

If the remaining errors came from poor discriminability, background clips would raise false alarms about as often as TV clips. At their oracle thresholds, the taggers instead raise false alarms on 46 to 48\% of the TV clips and on at most 3\% of the background clips, so TV clips account for 99 to 100\% of all their false alarms. Their \auc{TV/B}, 0.71 to 0.85, shows that TV audio raises their speech scores. Their \auc{L/TV} is only 0.64 to 0.71, highest for PaSST at 0.706 [0.578, 0.813], and 0.58 to 0.61 for the other detectors. No threshold can therefore detect most live speech without many false alarms on TV clips. Every detector classifies as speech 35 to 50\% of the TV clips, a positive rate between its rates on live-speech and background clips (Fig.~\ref{fig:grupos}). Separating live from TV speech requires source information, which these scores encode poorly and which a media sound detector such as that of Papayiannis et al.~\cite{papayiannis2018media} could provide.

\begin{figure}[t]
\centering
\includegraphics[width=\columnwidth]{figs/grupos_v4.pdf}
\caption{Every detector classifies as speech 35 to 50\% of the TV clips, a positive rate between its rates on live-speech and background clips. Positive rate, percentage of clips classified as speech, at the oracle threshold of each detector with TV speech labelled negative. Rows from top, two VADs, two Whisper models and four AudioSet taggers.}
\label{fig:grupos}
\end{figure}

With TV speech labelled positive, the taggers at their oracle thresholds still miss 34 to 54\% of the TV clips. We conjecture that these clips contain TV audio without speech, such as music or the sound effects of a game, because the annotation marks a source and not speech, which annotating speech in these clips would test. If the conjecture holds, the errors under both definitions come from scores that respond to speech from any source. One definition counts their responses to TV speech as false alarms, and the other counts TV clips without speech as misses.

So, for RQ3, the target definition accounts for nearly all the false alarms that the taggers keep at the oracle threshold, because TV audio raises their speech scores and no threshold on those scores separates live-speech from TV clips.

\section{Conclusion}
\label{sec:conclusion}

For discriminability (RQ1), the four AudioSet taggers separate live-speech from background clips with an AUROC of 0.93 or more, and the three hard-decision detectors separate them poorly. For threshold calibration (RQ2), the default threshold costs E-PANNs, AST and Silero VAD 12 to 19 points of BA, which a cross-validated threshold recovers for E-PANNs and AST. For the target definition (RQ3), nearly all the false alarms that the taggers keep at the oracle threshold fall on TV clips, which no detector discriminates well from live-speech clips.

Three checks follow for anyone who evaluates speech detectors on a corpus where the positive class depends on the application. Before comparing detectors, compute the AUROC between clips whose label does not depend on the definition, since only a low value there shows that the scores lack information about speech. Before attributing false alarms to poor discriminability, count those that fall on clips whose label depends on the definition, such as TV clips, since those call for source information and not for a better detector. Before adopting a default threshold, select one on other sessions of the same home, since a rescaling step in the pipeline or a clip-level output can move the useful range of the scores far from 0.5.

Beyond the limits stated above, the study covers one home, seven sessions and 107 background clips, which widens the intervals of RQ1. The cross-validated threshold comes from the same home and was not tested across homes. Decisions exist at only 21 thresholds, so every AUROC is approximate. The labels are weak, one per 4-s clip, so a clip with a brief word counts the same as one with continuous speech.

# Texto Y

\begin{abstract}
Off-the-shelf voice activity detectors, speech recognisers and audio taggers can detect speech in
domestic audio without in-domain training. In a home, however, the television (TV) also produces
speech, which only some applications must ignore. On recordings of one home, a benchmark found
none of eight such detectors clearly better than labelling every clip as speech, whatever the
label of TV audio. To identify the causes, we reanalyse their clip-level decisions with separate
labels for TV audio and for live speech from the people present. Four AudioSet taggers
discriminate live speech from clips without live speech or TV at an AUROC of at least 0.93. The
default threshold costs three detectors up to 19 points of balanced accuracy, recovered by a
threshold chosen on other recording sessions. Nearly all of the taggers' remaining false alarms fall on clips
with TV audio but no live speech, which no detector separates well from live speech. Measuring
discrimination on clips whose label does not depend on the TV, separately from errors on TV audio,
thus identifies the remedy a detector needs.
\end{abstract}

\begin{keywords}
speech detection, voice activity detection, audio tagging, domestic audio, evaluation
\end{keywords}

\section{Introduction}
\label{sec:intro}

Off-the-shelf models can detect speech in domestic audio without labelled recordings from the
home. Voice activity detectors (VADs) such as WebRTC VAD~\cite{wiseman_pywebrtcvad} and Silero
VAD~\cite{silero2024vad} output frame-wise speech decisions or probabilities, speech recognisers
such as Whisper~\cite{radford2023whisper} mark speech where they transcribe text, and audio taggers
trained on AudioSet~\cite{gemmeke2017audioset} score speech among hundreds of sound classes. In a
home, speech also reaches the microphone from a television (TV). Systems that respond to spoken
commands must not take TV speech as a command~\cite{ding2020personalvad, mallidi2018device,
papayiannis2018media}, while other applications need not ignore it. Whether TV speech is a positive
therefore depends on the application, and an evaluation has to fix a \emph{target definition}.

A public benchmark \todo{cita del benchmark} evaluated eight such detectors, without retraining, on
CHiME-Home~\cite{foster2015chimehome}, recordings of one family's living room. It used two target
definitions, with TV audio labelled negative, so that only \emph{live speech} from the people
present is positive, or with TV audio labelled positive. Under both, no detector exceeded by more
than 0.055 the F1 of the \emph{all-positive baseline}, which labels every clip as speech. That
baseline has a recall of one and a precision equal to the share of positive clips, so its F1 is
0.806 with TV audio labelled negative, when 67.5\% of the clips are positive, and 0.972 with TV
audio labelled positive, when 94.5\% are. A classifier without information about speech keeps the same precision
whatever it labels, while its recall grows with every clip it labels positive, so it maximises F1
by labelling every clip positive~\cite{lipton2014optimal}. Choosing the threshold by F1 can
therefore reduce a weak detector to the baseline, and figures near the baseline are uninformative
about the detectors. Nor do they show why the detectors err.

Whether a decision counts as an error depends on three elements, the score of the detector, the
threshold that turns the score into a decision, and the target definition that sets the label the
decision is compared with. Each element can cause errors, and each calls for a different remedy.
If the scores do not separate speech from other sounds, a failure of \emph{discriminability}, the
detector must be replaced or trained on in-domain data. If they separate speech but the threshold
does not match their distribution, a failure of \emph{threshold calibration}, another threshold
suffices. If the detector responds to TV speech that the target definition labels negative, the
errors stem from the target definition, which belongs to the evaluation rather than to the
detector, and avoiding them requires information about the source of the speech.

CHiME-Home allows the three causes to be isolated because it annotates the speech of the people
present (child, adult male and adult female) separately from the source ``video game or TV''. Its
clips fall into three groups. The 1314 \emph{live-speech clips} contain live speech, with or
without TV audio. The 525 \emph{TV clips} contain TV audio but no live speech. The 107
\emph{background clips} contain neither and may hold other household sounds. Both target
definitions label live-speech clips positive and background clips negative, and they differ only on
TV clips. The area under the ROC curve (AUROC) between live-speech and background clips therefore
measures discriminability under either definition. A misplaced threshold lowers balanced accuracy
(BA) below that of the \emph{oracle threshold}, which maximises BA on the evaluated clips, and
leaves the AUROC unchanged, since the AUROC is threshold-independent. Responses to TV speech raise
the scores of TV clips toward those of live-speech clips. With TV audio labelled negative, they
place false alarms on TV clips and lower the AUROC between live-speech and TV clips, even when the
AUROC between live-speech and background clips is high.

We reanalyse the clip-level decisions that the benchmark stored, adding a \emph{cross-validated
threshold}, chosen on the other recording sessions, and confidence intervals that account for
correlated clips. Each cause gives one research question.

\noindent\textbf{RQ1 (discriminability).} How well do the outputs of each detector separate
live-speech clips from background clips?

\noindent\textbf{RQ2 (threshold calibration).} How much BA does the default threshold of each
detector lose against the oracle threshold, and how much of that loss does the cross-validated
threshold recover?

\noindent\textbf{RQ3 (target definition).} With TV audio labelled negative, what share of the
false alarms falls on TV clips, and how well do the outputs separate live-speech clips from TV
clips?

\section{Related work}
\label{sec:related}

\noindent\textbf{Discriminability (RQ1).} The AudioSet taggers PANNs~\cite{kong2020panns},
E-PANNs~\cite{singh2023epanns}, AST~\cite{gong2021ast} and PaSST~\cite{koutini2022passt} learn the
speech classes jointly with all other AudioSet classes, and their authors evaluated them by mean
average precision over all classes, which averages speech with hundreds of other classes. Dinkel et
al.~\cite{dinkel2021vad} trained a VAD on the clip-level labels of AudioSet, with a tagger as
teacher, and evaluated it on real-world recordings. This shows that tagger outputs can supervise
speech detection, but not how well a tagger detects speech as released. Speech recognisers can
also produce text where there is no speech. Koenecke et al.~\cite{koenecke2024careless} found
hallucinated text in about 1\% of Whisper transcriptions, more often for speakers with long pauses,
and on audio without speech such text would make a Whisper-based detector raise false alarms. RQ1
measures how well these detectors, off the shelf, discriminate live speech in a home.

\noindent\textbf{Threshold calibration (RQ2).} The posterior probabilities of a classifier depend on
the class proportions of its training data, so a threshold fixed in training can be misplaced in a
deployment where the proportions differ. Saerens et al.~\cite{saerens2002adjusting} re-estimated
the new class proportions without labels and adjusted the outputs of the classifier to them. Our
cross-validated threshold instead requires labels from the domain but no model of the class
proportions. RQ2 asks how much of the loss at the default threshold it recovers.

\noindent\textbf{Target definition (RQ3).} Three works supply information about the source of the
speech. Ding et al.~\cite{ding2020personalvad} conditioned a VAD on the embedding of an enrolled
speaker. Mallidi et al.~\cite{mallidi2018device} distinguished device-directed utterances from
background speech, which in a living room includes TV speech. Papayiannis et
al.~\cite{papayiannis2018media} detected media sound, such as a TV that is on, with an F1 of 0.71
on 311\,h of home recordings. None of these works evaluates off-the-shelf detectors on clips
annotated separately for live speech and TV. The benchmark that did so reported, for each
definition, one figure over all clips, in which errors on TV clips and on background clips count
alike, so it conflates discriminability with responses to TV speech. RQ1 and RQ3 separate the two.

\section{Method}
\label{sec:method}

\subsection{Data and detectors}
\label{sec:data}

CHiME-Home~\cite{foster2015chimehome} was recorded in the living room of a family of two adults and
two children, with a TV. We use its 1946 clips of 4\,s at 16\,kHz on which at least two of three
annotators agreed on every label. They come from seven recording sessions, divided into 58
continuous segments.

WebRTC VAD~\cite{wiseman_pywebrtcvad} is a likelihood-ratio test on Gaussian mixtures of speech and
noise in six frequency bands, run in its most aggressive mode, with a decision every 10\,ms. Silero
VAD~\cite{silero2024vad} is a network of about 2\,MB that outputs a speech probability every 32\,ms.
With Whisper tiny and Whisper small~\cite{radford2023whisper} (39\,M and 244\,M parameters), every
frame inside a region that the model transcribes counts as speech. The taggers are PANNs in its
CNN14 variant with frame-wise outputs~\cite{kong2020panns, kong2020zenodo} (81\,M), E-PANNs, a
pruned CNN14 with a single clip-level output (24\,M), and AST and PaSST (87\,M each), also with
clip-level outputs. The speech score of a tagger is its highest probability among the ten AudioSet
speech and singing classes. Frame-wise scores and decisions are aggregated by their maximum over
the clip, so a clip is speech if any of its frames is.

The benchmark stored the decision of each detector on each clip at 21 thresholds, from 0 to 1 in
steps of 0.05. Silero VAD and the taggers give continuous scores. WebRTC VAD and the two Whisper
models give only decisions, so each of these \emph{decision-only detectors} has a single operating
point. Its trapezoidal ROC curve between two groups then has an area of $(1 + \mathrm{TPR} -
\mathrm{FPR})/2$, which is its BA between them.

Two steps of the benchmark pipeline change the scale of the scores, and we keep them because only
the stored decisions exist. For Silero VAD, the pipeline applies a logistic function to an output
that is already a probability, which maps $[0, 1]$ to $[0.50, 0.73]$. The map is monotonic and
preserves the order of the clips, but it places every score at or above the default threshold of
0.5 and leaves only four of the 21 thresholds (0.55 to 0.70) inside the range. For AST, the
pipeline normalises the 527 logits with a softmax, although AST was trained with an independent
sigmoid per class. Co-occurring classes then compete for probability, which lowers the speech score
when several are active and can change the order of the clips. Our results for these two detectors
describe them as run in this pipeline, not as published.

\subsection{Measures}
\label{sec:measures}

For RQ1, we compute the AUROC between live-speech and background clips as the trapezoidal area
under the ROC curve through the operating points of the 21 thresholds. For RQ2, we compare
thresholds by BA rather than F1, because the all-positive baseline obtains a BA of 50\% under both
definitions, unlike its F1 (Sec.~\ref{sec:intro}). The \emph{default threshold} is 0.5, which the
Silero VAD documentation recommends~\cite{silero2024vad} and which we also adopt for the taggers,
whose scores are also probabilities. The oracle threshold, which no deployed system knows, serves
as a ceiling. The cross-validated threshold for the clips of each session maximises BA on the other
six sessions, so it uses no labels from the evaluated session.
For RQ3, we compute the share of false alarms that fall on TV clips, the AUROC between pairs of
groups and the \emph{positive rate}, the percentage of clips in a group that a detector labels as
speech. Unless stated otherwise, BA, the oracle threshold and false alarms refer to TV audio
labelled negative.

Clips from one continuous recording are correlated. The 95\% confidence intervals therefore come
from a cluster bootstrap with 2000 resamples of the 58 segments, in which the oracle and
cross-validated thresholds are chosen again in each resample. The groups, the cross-validated
threshold and the bootstrap are ours and were defined after the aggregate results of the benchmark
were known, so the analysis is exploratory. Code is available at \todo{enlace anónimo}.

\section{Results}
\label{sec:results}

\subsection{Discriminability (RQ1)}
\label{sec:rq1}

Table~\ref{tab:main} gives in its first column the AUROC between live-speech and background clips,
for which chance is 0.5. The four taggers separate the two groups, from 0.934 for E-PANNs to 0.985
[0.976, 0.992] for PaSST, and at their oracle thresholds they detect 83 to 90\% of the live-speech
clips with at most 3\% false alarms on background clips. Silero VAD reaches 0.801 [0.746, 0.849],
which probably underestimates its discriminability, because a trapezoidal area through the four
thresholds inside its score range lies below a concave ROC curve.

\begin{table}[t]
\centering
\caption{The taggers discriminate live speech from background clips (RQ1), the cross-validated
threshold recovers what the default threshold costs E-PANNs, AST and Silero VAD (RQ2), and no
detector separates live speech well from TV clips (RQ3). L/B and L/TV are the AUROC between
live-speech clips and background or TV clips. BA (\%) is given at the default (0.5),
cross-validated and oracle thresholds with TV audio labelled negative, and BA$^{+}$ at the oracle
threshold with TV audio labelled positive. $^\dagger$Decision-only detector, whose single operating
point gives the same BA at every threshold. $^\ddagger$The pipeline changes the scale of the scores
(Sec.~\ref{sec:data}).}
\label{tab:main}
\setlength{\tabcolsep}{4pt}
\small
\begin{tabular}{@{}lcccccc@{}}
\toprule
 & RQ1 & \multicolumn{3}{c}{RQ2, BA (\%)} & \multicolumn{2}{c}{RQ3} \\
\cmidrule(lr){2-2}\cmidrule(lr){3-5}\cmidrule(l){6-7}
Detector & L/B & Default & Cross-val. & Oracle & L/TV & BA$^{+}$ \\
\midrule
\filas
\bottomrule
\end{tabular}
\end{table}

The decision-only detectors reach 0.628 to 0.773 and fail in different ways. WebRTC VAD labels 42\%
of the background clips as speech. Since a clip is speech if any of its 400 frames of 10\,ms is, a
per-frame false-alarm rate of 0.14\% would produce that rate with independent frames, and a rule
that requires several speech frames would probably lower it. The two Whisper models miss 43\% of
the live-speech clips. We conjecture that these clips hold short, distant or children's speech that
Whisper does not transcribe, which listening to them would test. Whisper small also labels 19\% of
the background clips as speech, against 3\% for Whisper tiny, possibly through text hallucinated
on audio without speech (Sec.~\ref{sec:related}). So, for RQ1, the scores of the taggers hold the
information needed to separate live speech from background clips, and poor discriminability
explains little of their errors. The decision-only
detectors discriminate poorly and have no threshold to tune, so their remedy is another detector or
another aggregation rule.

\subsection{Threshold calibration (RQ2)}
\label{sec:rq2}

Since the taggers discriminate live speech, most of their errors come from the other two causes,
the threshold or the target definition. Against the oracle threshold, PANNs loses less than one point
of BA at the default threshold and PaSST 4.8 points. E-PANNs loses 19.2 points and AST 18.0,
because at 0.5 they detect only 36 and 39\% of the live-speech clips. Silero VAD loses 12.0 points,
because at 0.5 it labels every clip as speech and stays at the 50.0\% of the all-positive baseline.

The losses have different origins. For Silero VAD and AST, the loss comes from the pipeline transformations. No
score of Silero VAD reaches 0.75, as the logistic map to $[0.50, 0.73]$ predicts
(Sec.~\ref{sec:data}), and the oracle threshold of AST drops to 0.15, consistent with a softmax that
spreads probability over co-occurring classes. E-PANNs undergoes no transformation, but its oracle
threshold is 0.05, the lowest above zero, against 0.80 for PANNs, which takes the maximum of its
frame-wise scores. We conjecture that the single clip-level output of E-PANNs gives low scores to
clips with brief speech, which frame-wise scores would test.

The cross-validated threshold recovers these losses. Its gains over the default threshold are 17.5
[12.1, 23.0] points for AST and 19.2 [14.8, 22.9] for E-PANNs, which brings both within half a
point of the oracle threshold. For Silero VAD the gain is 12.0 points, but its interval of
[$-3.8$, 20.0] includes zero, because with only four thresholds inside its score range a threshold
chosen on other sessions can land far from the best one for the evaluated session. So, for RQ2,
the default threshold fails where the pipeline or a clip-level output shifts the scores, and the
other sessions of the same home suffice to correct it. Even at the oracle threshold, however, the
taggers reach only 72 to 75\% BA, against 87 to 91\% with TV audio labelled positive. Since the two
definitions differ only on the 525 TV clips, the gap arises there.

\subsection{Target definition (RQ3)}
\label{sec:rq3}

At their oracle thresholds, the taggers label 46 to 48\% of the TV clips as speech, and these clips
account for 99 to 100\% of their false alarms. Their AUROC between TV and background clips, 0.71 to
0.85, shows that TV audio raises their speech scores. Between live-speech and TV clips, their AUROC
is 0.64 to 0.71, highest for PaSST at 0.706 [0.578, 0.813], and that of the other detectors is 0.58
to 0.61. No threshold can therefore detect most live speech without many false alarms on TV clips.
Separating live from TV speech calls for source information, which a media-sound detector such as
that of Papayiannis et al.~\cite{papayiannis2018media} could supply and which these scores encode
weakly. Every detector labels 35 to 50\% of the TV clips as speech, a rate between its rates on
live-speech and background clips (Fig.~\ref{fig:grupos}).

\begin{figure}[t]
\centering
\includegraphics[width=\columnwidth]{figs/grupos.pdf}
\caption{Every detector labels TV clips as speech at a rate between its rates on live-speech and
background clips. Positive rate, the percentage of clips in a group labelled as speech, at the
oracle threshold with TV audio labelled negative. Horizontal lines separate the VADs, the speech
recognisers and the AudioSet taggers.}
\label{fig:grupos}
\end{figure}

With TV audio labelled positive, the taggers still miss 34 to 54\% of the TV clips at the oracle
thresholds for that definition. We conjecture that these clips contain TV audio without speech,
such as music or game effects, because the annotation marks a source and not speech. Annotating
speech in them would test it. If so, the errors under both definitions come from scores that
respond to speech from any source. One definition counts the responses to TV speech as false
alarms, and the other counts the TV clips without speech as misses. So, for RQ3, with TV audio
labelled negative almost all the false alarms of the taggers stem from the target definition.

\section{Conclusion}
\label{sec:conclusion}

The eight detectors fail to clearly exceed the all-positive baseline for different reasons. For
RQ1, the taggers discriminate live speech from background clips, whereas the decision-only
detectors do not. For RQ2, the default threshold costs three detectors much of their BA, and the
cross-validated threshold recovers it. For RQ3, with TV audio labelled negative, nearly all
remaining false alarms of the taggers fall on TV clips, which no detector separates well from live
speech.

These answers give three checks for evaluating speech detectors where the positive class is
ambiguous. Before comparing detectors, compute the AUROC between clips whose label does not depend
on the definition, because elsewhere a low value can also come from responses to speech that the
definition labels negative.
Before attributing false alarms to poor discriminability, count those that fall on clips whose
label depends on the definition, such as TV clips, since they call for source information
(Sec.~\ref{sec:rq3}). Before discarding a detector for a low BA at its default threshold, compare that
BA with the BA at a threshold chosen on other sessions of the same home, because a pipeline step or a
clip-level output can move the scores away from the default (Sec.~\ref{sec:rq2}).

The study covers one home and seven sessions, and its 107 background clips widen the intervals of
RQ1. The cross-validated threshold comes from the same home and was not tested across homes. The
AUROC is approximate because decisions exist only at 21 thresholds. The labels are weak, one per
4\,s clip, so a clip with one brief word counts the same as a clip with continuous speech.
