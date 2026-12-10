# Reference copy

Context: Slogans, coaching and decorative wording obscure the distinctions between entries.

Decision: Use dictionary labels, single-clause usage contexts and independently written paired English/Japanese. Keep Japanese terse, using nominal endings or declarative forms. Remove introductory taglines. Store the banned phrases and UI length limits in the localisation skill and lint all paired data strings.

Why: The text should identify forms, contexts and attributed readings precisely.

Consequences: Tests reject banned phrases, UI strings above 64 English or 40 Japanese characters, and two or more verbless sentence fragments. The fragment detector is deliberately a conservative heuristic; editorial review remains necessary. Source titles and paraphrases remain paired, with claims and constructed readings distinguished.
