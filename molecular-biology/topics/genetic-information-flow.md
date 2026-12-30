# DNA complement, transcription and translation

Status: draft
Tags: DNA replication; RNA transcription; genetic code; translation; reading frame

## Concepts

DNA copying uses complementary bases A–T and C–G. The opposite strand read 5′ to 3′ is the reverse complement. An idealized RNA copy of a supplied coding-strand fragment replaces T with U. Translation reads RNA codons in a defined frame using the standard genetic code; stop codons terminate the toy translation.

## Worked example

The short artificial coding fragment ATGGCTTAA becomes AUGGCUUAA, and its chosen frame maps to methionine, alanine, then stop. A reverse complement is an alphabet operation, not a laboratory replication process.

## Limitations and safety

Short synthetic alphabet exercise only, maximum 60 bases. No functional genes, organisms, sequence design, expression prediction, promoter selection, splicing, non-standard genetic codes or laboratory procedures. Translation begins at the given frame, not at an automatically inferred initiation site.

## Simulation

Run [simulation.py](../simulations/genetic-information-flow/simulation.py) with Python 3.10+; standard-library-only standalone educational CSV. [Tests](../simulations/genetic-information-flow/test_simulation.py) check key properties. Related interactive source (not necessarily the identical model): [dna.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/dna.js).

## Further reading

- [OpenStax Biology 2e §15.1](https://openstax.org/books/biology-2e/pages/15-1-the-genetic-code) — fundamental model or concept; checked 2026-12-30. Original teaching example; independent review pending.
- [OpenStax Biology 2e §14.3](https://openstax.org/books/biology-2e/pages/14-3-basics-of-dna-replication) — complement and replication concepts.
