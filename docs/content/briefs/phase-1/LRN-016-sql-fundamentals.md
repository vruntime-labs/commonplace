# LRN-016 — SQL and Relational Database Fundamentals

**Status:** Draft brief for maintainer review  
**Backlog priority:** P0  
**Proposed content form:** Tutorial / Guide  
**Proposed category:** Software Architecture  
**Proposed slug:** `sql-fundamentals`  
**Proposed route (not implemented):** `/commonplace/learn/sql-fundamentals/`  
**Provenance if editorially authored:** `commonplace_editorial`  
**Author / database reviewer:** Unassigned

## Purpose

Teach readers to model a small set of related data and predict what SQL queries return. Move from tables and keys to joins, constraints and transactions using a tiny, coherent example that can be run and modified.

## Audience and prerequisites

- **Reader:** New developers, self-taught builders and developers who need a sound relational-data foundation.
- **Prerequisites:** Basic programming concepts and familiarity with rows and columns; no database administration experience required.
- **Learning outcomes:** Explain tables, rows and relationships; identify primary and foreign keys; write basic SELECT queries and joins; understand constraints and NULL; and describe the purpose of a transaction.

## SEO brief

- **Primary keyword:** `SQL fundamentals`
- **Secondary queries:** `primary key vs foreign key with examples`; `inner join vs left join with missing rows`; `SQL transactions commit and rollback example`
- **Intent:** Informational / hands-on beginner tutorial. Validate the exact SERP format before writing.
- **Observed format sample:** PostgreSQL's official tutorial provides runnable introductory SQL; its join lesson includes query examples and result tables, while constraints and transactions have separate reference sections.
- **SEO title:** SQL Fundamentals: Tables, Keys and Joins (41 characters)
- **Meta description:** Learn relational database basics with tables, keys, joins, constraints, and transactions through small, runnable PostgreSQL examples. (133 characters)
- **Slug:** `sql-fundamentals`
- **Proposed H1:** SQL and Relational Database Fundamentals

## Editorial angle

Use a tiny reading-list database with authors, books and saved items. Ask the reader to predict each query result before showing it. Include an unmatched row, a one-to-many relationship, a violated constraint and a transaction that is rolled back. Explain why the result follows from the data model rather than memorising query syntax.

## Outline

1. **What is a relational database?** Explain tables, rows, columns and relationships using the running example.
2. **How do primary keys and foreign keys work?** Show uniqueness and referential integrity with concrete rows.
3. **How do you read and filter data with SELECT?** Introduce projection, filtering, sorting and limiting results.
4. **How do SQL joins combine related tables?** Compare INNER JOIN and LEFT JOIN, including unmatched rows and one-to-many results.
5. **What do constraints protect?** Explain NOT NULL, UNIQUE, CHECK and foreign-key constraints.
6. **What is NULL, and why does it behave differently?** Cover unknown/missing values and three-valued logic without overcomplicating the introduction.
7. **What is a database transaction?** Explain BEGIN, COMMIT and ROLLBACK with a small multi-step change.
8. **How can you practise safely?** Provide a resettable schema, seed data and short exercises.

## Required examples and practice

- A compact schema with at least two related tables and a foreign key.
- Queries for selecting, filtering, ordering, INNER JOIN and LEFT JOIN.
- An example where one parent row joins to multiple child rows.
- A constraint violation and an explanation of the database response.
- A transaction that can be committed or rolled back.
- A reader exercise: predict query results before running them, then explain the role of each key and join.

## Accuracy guardrails

- Pin the PostgreSQL major version used for testing; the official `/current/` documentation path changes over time.
- Label PostgreSQL-specific syntax and behavior; do not present every feature as universal SQL.
- Do not imply row order is guaranteed without ORDER BY.
- Explain that NULL is not zero or an empty string and that ordinary equality comparisons with NULL do not behave like comparisons with ordinary values.
- Explain that joins can produce multiple rows for one entity when relationships are one-to-many.
- Do not describe a transaction as a backup or claim every database has identical isolation behavior.

## Internal links

Planned relationships only; create links after destination pages exist.

| Related article | Placement | Reason |
|---|---|---|
| LRN-014 — HTTP, REST and API Design Fundamentals | Data modelling section | Contrast API resources with persistence tables. |
| LRN-021 — Debugging: A Systematic Approach | Query troubleshooting section | Investigate missing or unexpected result rows. |

## Further reading / primary sources

- [PostgreSQL — Tutorial](https://www.postgresql.org/docs/current/tutorial.html)
- [PostgreSQL — Joins between tables](https://www.postgresql.org/docs/current/tutorial-join.html)
- [PostgreSQL — Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [PostgreSQL — Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [PostgreSQL — SELECT](https://www.postgresql.org/docs/current/sql-select.html)

## Reader experience and accessibility

- Provide a reset script so readers can safely rerun the tutorial.
- Present query output as real HTML tables with captions and header cells in the published article.
- Explain result tables in nearby prose; don't rely on syntax highlighting or color to convey relationships.
- Keep SQL examples short, labelled and readable on mobile.

## FAQs to validate before drafting

- What is a relational database?
- What is the difference between a primary key and a foreign key?
- What is the difference between INNER JOIN and LEFT JOIN?
- Why does SQL use NULL?
- What does a database transaction do?

## Internal CTA

Link to the API design guide for the application-facing layer and the debugging guide for query investigation once those articles are published.

## Verification before publication

- Run every SQL example on the stated PostgreSQL version.
- Include expected output for each important query.
- Check reset and rollback instructions for safe repeatability.
- Have a database-experienced reviewer validate the model, joins and transaction explanation.
