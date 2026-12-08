# UI smell decision guide

Inspired by [LLM UI Smells](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb). These are diagnostic heuristics, not universal bans.

| Smell | Better default | Legitimate exception |
| --- | --- | --- |
| Decorative technical overlines | A meaningful heading | Actual category or identifier |
| Internal architecture in interface text | User outcome | Privacy, export or developer information that affects a decision |
| Invented or permanently animated status | Real actionable state | Actual live connection or ongoing operation |
| Stock violet gradients and luminous backdrops | Product-specific palette | Established branding or meaningful visualization |
| Repeated bordered boxes and ornamental tabs | Group through spacing, lists or typography | Distinct objects or interactive boundaries |
| Gratuitous symbols and emoji | Consistent functional icons or plain text | User content or a justified expressive brand |
| Promotional filler in task screens | Concrete actions and outcomes | Supported, relevant marketing claims |
| Predictable cream/serif/monospace makeover | A direction suited to the audience | An editorial identity that genuinely fits |

For every suspect element, ask whether removing it would harm comprehension, task completion, meaningful feedback or brand recognition. If not, simplify it. Avoid replacing a visual cliché with a different cliché.
