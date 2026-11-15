# Data Modeling for Data Engineering — Interview Preparation Checklist

**Focus:** Data modeling concepts, dimensional design, warehouse/lakehouse modeling, SQL implementation, and interview design scenarios.

**Checkpoint:** Leave blank until completed; type `DONE` yourself. A topic is complete when you can explain it, design an example, and defend trade-offs.

**Total:** 13 phases · 215 topics.

## Phase progress summary

| Phase | Area | Topics | Checkpoint |
|---:|---|---:|:---:|
| 1 | Data Modeling Fundamentals | 14 |  |
| 2 | Relational Modeling and Normalization | 16 |  |
| 3 | Dimensional Modeling Foundations | 18 |  |
| 4 | Fact Table Design | 18 |  |
| 5 | Dimension Table Design | 17 |  |
| 6 | Slowly Changing Dimensions | 17 |  |
| 7 | Data Warehouse and Lakehouse Modeling | 16 |  |
| 8 | Modeling Real-World Business Domains | 16 |  |
| 9 | Data Modeling for Pipelines and CDC | 17 |  |
| 10 | Physical Design and Performance | 16 |  |
| 11 | Governance, Quality and Model Testing | 16 |  |
| 12 | Practical Tools and Implementation | 14 |  |
| 13 | Interview Design Problems and Mock Rounds | 20 |  |

---

## Phase 1 — Data Modeling Fundamentals

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 1.1 | What data modeling is and why it matters |  |
| 1.2 | Conceptual vs logical vs physical data models |  |
| 1.3 | Entities, attributes and relationships |  |
| 1.4 | Business requirements to data model |  |
| 1.5 | Business processes, events and grain |  |
| 1.6 | Cardinality: one-to-one, one-to-many, many-to-many |  |
| 1.7 | Optionality and nullability |  |
| 1.8 | Primary, candidate, natural and surrogate keys |  |
| 1.9 | Foreign keys and referential integrity |  |
| 1.10 | Composite keys and uniqueness |  |
| 1.11 | ER diagrams and crow's foot notation |  |
| 1.12 | Naming conventions and data dictionaries |  |
| 1.13 | Operational vs analytical data models |  |
| 1.14 | Model assumptions and stakeholder validation |  |


## Phase 2 — Relational Modeling and Normalization

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 2.1 | Relational model: tables, tuples and attributes |  |
| 2.2 | Functional dependencies |  |
| 2.3 | Insertion, update and deletion anomalies |  |
| 2.4 | First normal form (1NF) |  |
| 2.5 | Second normal form (2NF) |  |
| 2.6 | Third normal form (3NF) |  |
| 2.7 | Boyce–Codd normal form (BCNF) |  |
| 2.8 | Fourth and fifth normal forms: overview |  |
| 2.9 | Normalization vs denormalization trade-offs |  |
| 2.10 | One-to-many relationship implementation |  |
| 2.11 | Many-to-many bridge/junction tables |  |
| 2.12 | Self-referencing and hierarchical relationships |  |
| 2.13 | Weak entities and identifying relationships |  |
| 2.14 | Integrity constraints and defaults |  |
| 2.15 | Modeling optional and multi-valued attributes |  |
| 2.16 | Choosing appropriate SQL data types |  |


## Phase 3 — Dimensional Modeling Foundations

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 3.1 | OLTP vs OLAP workloads |  |
| 3.2 | Kimball dimensional modeling concepts |  |
| 3.3 | Facts vs dimensions |  |
| 3.4 | Declare the business process |  |
| 3.5 | Declare the grain before choosing facts |  |
| 3.6 | Identify dimensions |  |
| 3.7 | Identify facts and measures |  |
| 3.8 | Star schema |  |
| 3.9 | Snowflake schema |  |
| 3.10 | Star vs snowflake trade-offs |  |
| 3.11 | Conformed dimensions |  |
| 3.12 | Bus matrix and enterprise dimensional architecture |  |
| 3.13 | Additive, semi-additive and non-additive measures |  |
| 3.14 | Measures vs calculated metrics |  |
| 3.15 | Dimensions vs descriptive attributes |  |
| 3.16 | Fact-to-dimension key relationships |  |
| 3.17 | Avoiding fanout and double counting |  |
| 3.18 | Dimension surrogate keys |  |


## Phase 4 — Fact Table Design

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 4.1 | Transaction fact tables |  |
| 4.2 | Periodic snapshot fact tables |  |
| 4.3 | Accumulating snapshot fact tables |  |
| 4.4 | Factless fact tables |  |
| 4.5 | Choosing fact table grain |  |
| 4.6 | Atomic vs aggregated facts |  |
| 4.7 | Degenerate dimensions |  |
| 4.8 | Foreign keys and fact table primary keys |  |
| 4.9 | Multiple dates and role-playing date keys |  |
| 4.10 | Handling null or unknown foreign keys |  |
| 4.11 | Events, transactions and state changes |  |
| 4.12 | Modeling refunds, cancellations and reversals |  |
| 4.13 | Measures, units and currency |  |
| 4.14 | Semi-additive balances and snapshots |  |
| 4.15 | Many-to-many facts and allocation |  |
| 4.16 | Avoiding mixed-grain fact tables |  |
| 4.17 | Late-arriving facts |  |
| 4.18 | Fact table partitioning considerations |  |


## Phase 5 — Dimension Table Design

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 5.1 | Dimension table structure |  |
| 5.2 | Surrogate vs natural business keys |  |
| 5.3 | Conformed dimensions |  |
| 5.4 | Date dimension |  |
| 5.5 | Time dimension |  |
| 5.6 | Role-playing dimensions |  |
| 5.7 | Junk dimensions |  |
| 5.8 | Degenerate dimensions: when to use |  |
| 5.9 | Mini-dimensions |  |
| 5.10 | Outrigger dimensions |  |
| 5.11 | Hierarchies and drill-down paths |  |
| 5.12 | Ragged hierarchies |  |
| 5.13 | Unknown, not-applicable and missing members |  |
| 5.14 | High-cardinality dimensions |  |
| 5.15 | Multi-valued dimensions and bridge tables |  |
| 5.16 | Managing descriptive attributes |  |
| 5.17 | Dimension data quality and uniqueness |  |


## Phase 6 — Slowly Changing Dimensions

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 6.1 | Why historical dimension tracking matters |  |
| 6.2 | SCD Type 0: retain original values |  |
| 6.3 | SCD Type 1: overwrite attributes |  |
| 6.4 | SCD Type 2: add historical versions |  |
| 6.5 | SCD Type 3: limited previous values |  |
| 6.6 | Other SCD patterns: overview |  |
| 6.7 | Business key vs surrogate version key |  |
| 6.8 | Effective start/end dates and current flags |  |
| 6.9 | Half-open date intervals and boundary rules |  |
| 6.10 | Detecting changed attributes |  |
| 6.11 | Hash comparison and its limitations |  |
| 6.12 | SCD Type 2 SQL implementation |  |
| 6.13 | Late-arriving dimension changes |  |
| 6.14 | Retroactive corrections and history repair |  |
| 6.15 | Preventing overlapping active versions |  |
| 6.16 | Idempotent SCD loads |  |
| 6.17 | Testing SCD history correctness |  |


## Phase 7 — Data Warehouse and Lakehouse Modeling

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 7.1 | Data warehouse architecture basics |  |
| 7.2 | Operational data store (ODS) |  |
| 7.3 | Data lake vs data warehouse vs lakehouse |  |
| 7.4 | Bronze, Silver and Gold layers |  |
| 7.5 | Raw, staging, intermediate and marts |  |
| 7.6 | Kimball vs Inmon approaches |  |
| 7.7 | Data Vault 2.0 basics: hubs, links and satellites |  |
| 7.8 | Data Vault vs dimensional model |  |
| 7.9 | One Big Table (OBT) trade-offs |  |
| 7.10 | Normalized core vs dimensional marts |  |
| 7.11 | Batch vs streaming model implications |  |
| 7.12 | Schema-on-read vs schema-on-write |  |
| 7.13 | Open table formats: Delta Lake, Iceberg and Hudi overview |  |
| 7.14 | Modeling semi-structured JSON data |  |
| 7.15 | Evolving models across layers |  |
| 7.16 | Choosing a modeling approach for a use case |  |


## Phase 8 — Modeling Real-World Business Domains

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 8.1 | Customers and customer identities |  |
| 8.2 | Orders, order lines and payments |  |
| 8.3 | Products, categories and changing prices |  |
| 8.4 | Inventory movements and stock balances |  |
| 8.5 | Suppliers and purchase orders |  |
| 8.6 | Shipments, deliveries and returns |  |
| 8.7 | Banking accounts and transactions |  |
| 8.8 | Loans, repayments and credit risk |  |
| 8.9 | Subscriptions, renewals and churn |  |
| 8.10 | Web events, sessions and attribution |  |
| 8.11 | Users, organizations and memberships |  |
| 8.12 | Financial transactions and double-entry concepts |  |
| 8.13 | Modeling many-to-many relationships in analytics |  |
| 8.14 | Business metric definitions and grain alignment |  |
| 8.15 | Multi-currency and timezone considerations |  |
| 8.16 | Privacy-sensitive attributes and access boundaries |  |


## Phase 9 — Data Modeling for Pipelines and CDC

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 9.1 | Source-to-target mapping |  |
| 9.2 | Source system keys and identifier reconciliation |  |
| 9.3 | Full refresh vs incremental models |  |
| 9.4 | Change Data Capture (CDC) fundamentals |  |
| 9.5 | Insert/update/delete semantics |  |
| 9.6 | Soft deletes vs hard deletes |  |
| 9.7 | Tombstones and deleted records |  |
| 9.8 | Event time vs processing time |  |
| 9.9 | Late-arriving and out-of-order events |  |
| 9.10 | Deduplication keys and tie-breaking |  |
| 9.11 | Idempotent transformations |  |
| 9.12 | Upsert and merge design |  |
| 9.13 | Watermarks and checkpoint state |  |
| 9.14 | Schema drift and evolution |  |
| 9.15 | Backfills and historical reprocessing |  |
| 9.16 | Reconciliation between source and target |  |
| 9.17 | Audit columns and lineage metadata |  |


## Phase 10 — Physical Design and Performance

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 10.1 | Logical vs physical model decisions |  |
| 10.2 | Index selection and trade-offs |  |
| 10.3 | Columnar vs row-oriented storage |  |
| 10.4 | Partitioning by date and other keys |  |
| 10.5 | Partition pruning |  |
| 10.6 | Clustering and sort keys |  |
| 10.7 | Data distribution and skew |  |
| 10.8 | Compression and encoding basics |  |
| 10.9 | Cardinality and selectivity |  |
| 10.10 | Materialized views and aggregate tables |  |
| 10.11 | Pre-aggregation and rollups |  |
| 10.12 | Query join patterns and model performance |  |
| 10.13 | Storage cost vs query speed |  |
| 10.14 | High-volume fact table design |  |
| 10.15 | Performance validation with query plans |  |
| 10.16 | When to denormalize |  |


## Phase 11 — Governance, Quality and Model Testing

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 11.1 | Data dictionary and model documentation |  |
| 11.2 | Business glossary and metric ownership |  |
| 11.3 | Data lineage and impact analysis |  |
| 11.4 | Data contracts and schema compatibility |  |
| 11.5 | Primary key uniqueness tests |  |
| 11.6 | Foreign key relationship tests |  |
| 11.7 | NOT NULL and accepted-value tests |  |
| 11.8 | Freshness and completeness tests |  |
| 11.9 | Reconciliation and balance checks |  |
| 11.10 | Historical accuracy and SCD tests |  |
| 11.11 | PII classification and data minimization |  |
| 11.12 | Role-based access and row-level security |  |
| 11.13 | Retention, deletion and compliance requirements |  |
| 11.14 | Versioning and migration of models |  |
| 11.15 | Model review and change management |  |
| 11.16 | Monitoring model quality over time |  |


## Phase 12 — Practical Tools and Implementation

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 12.1 | ER diagram tools and notation |  |
| 12.2 | Design an ERD from a business scenario |  |
| 12.3 | Translate ERD into SQL DDL |  |
| 12.4 | Create normalized PostgreSQL tables |  |
| 12.5 | Create a star schema in PostgreSQL |  |
| 12.6 | Build date and customer dimensions |  |
| 12.7 | Build transaction and snapshot facts |  |
| 12.8 | Implement SCD Type 1 and Type 2 with SQL |  |
| 12.9 | dbt model fundamentals: ref, source and materializations |  |
| 12.10 | dbt staging, intermediate and mart layers |  |
| 12.11 | dbt schema tests and documentation |  |
| 12.12 | dbt incremental model concepts |  |
| 12.13 | Validate model with sample data and edge cases |  |
| 12.14 | Explain model choices and trade-offs in an interview |  |


## Phase 13 — Interview Design Problems and Mock Rounds

| No. | Topic | Checkpoint |
|---:|---|:---:|
| 13.1 | Design an e-commerce OLTP ER model |  |
| 13.2 | Design an e-commerce sales star schema |  |
| 13.3 | Design a banking transaction analytics model |  |
| 13.4 | Design a credit risk analytics mart |  |
| 13.5 | Design an inventory and supply chain model |  |
| 13.6 | Design a ride-sharing trips model |  |
| 13.7 | Design a subscription revenue model |  |
| 13.8 | Design a clickstream events model |  |
| 13.9 | Design a customer 360 model |  |
| 13.10 | Choose grain, facts and dimensions for a new requirement |  |
| 13.11 | Explain star vs snowflake vs normalized schema |  |
| 13.12 | Resolve many-to-many and fanout issues |  |
| 13.13 | Design SCD Type 2 for customer address history |  |
| 13.14 | Model refunds, returns and cancellations |  |
| 13.15 | Handle late-arriving events and corrections |  |
| 13.16 | Propose a CDC-to-warehouse model |  |
| 13.17 | Optimize a slow model with large fact tables |  |
| 13.18 | Create data quality checks for a proposed schema |  |
| 13.19 | Explain a model using an ERD and SQL examples |  |
| 13.20 | Timed mock data modeling interview |  |


---

## Completion standard

| Requirement | Checkpoint |
|---|:---:|
| Explain the concept without notes |  |
| Draw a model or diagram for a realistic example |  |
| Implement or validate it using SQL where applicable |  |
| Explain trade-offs, edge cases and correctness |  |
| Answer an interview follow-up independently |  |

## Interview priority

**Highest priority:** Grain; facts and dimensions; star/snowflake; normalization; keys and relationships; fact table types; SCD Type 1/2; conformed dimensions; source-to-target mappings; deduplication; incremental models; fanout/double counting; real-world schema design.

**Next priority:** Lakehouse layers, Data Vault overview, physical optimization, data contracts, dbt modeling and governance.

**Scope note:** This is a broad preparation syllabus, not a guarantee of what a specific employer will ask. SQL coding and platform-specific implementation are complementary preparation tracks.
