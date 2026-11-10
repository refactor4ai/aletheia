# Aletheia --- Technical Blueprint

**Version:** 1.0\
**Date:** 8 November 2026\
**Deployment:** Local-first, self-hosted\
**Primary research objective:** Historical reconstruction and
evidence-aware biblical research

------------------------------------------------------------------------

## 0. Executive summary

Aletheia is a local-first Biblical Historical Intelligence
Platform. It represents biblical texts, textual traditions,
original-language data, people, places, events, political entities,
material culture, claims, sources and interpretations in a unified,
provenance-aware knowledge model.

It is not simply a Bible reader with a chatbot. Its core is a temporal
property graph connected to a relational evidence catalogue, a vector
index and geospatial data. A question is answered by retrieving passages
and source records, traversing relevant relationships, comparing
competing hypotheses, and presenting a traceable explanation.

### Decisions fixed for this blueprint

-   **Coverage:** Configurable multi-canon coverage. Canon membership is
    a first-class data object; no canon is silently treated as
    universal.
-   **Historical priority:** Chronology, people, places, kingdoms,
    events, external sources, archaeological evidence and competing
    historical reconstructions receive first-class support.
-   **Deployment:** Local-first. No cloud model or hosted database is
    required for normal operation.
-   **Data principle:** Separate source statements, extracted
    observations, scholarly claims, interpretations and model-generated
    hypotheses.
-   **Evidence principle:** No single opaque confidence score. Evaluate
    support dimensions independently and preserve counter-evidence.
-   **Licensing principle:** Every source, dataset, translation, model
    and derived asset has a recorded licence and permitted-use status.

### Non-goals for the first MVP

-   Declaring theological questions settled.
-   Automatically deciding which chronology is correct.
-   Treating all biblical canons as identical.
-   Treating archaeological silence as proof that an event did not
    happen.
-   Using an LLM's fluent answer as evidence.
-   Redistributing copyrighted translations without permission.

------------------------------------------------------------------------

# C1. Master system architecture

``` mermaid
flowchart TB
    U[Researcher] --> UI[React + TypeScript UI]
    UI --> API[FastAPI Application API]
    API --> AUTH[Local users / roles]
    API --> INPUTSCAN[Direct-input injection screening]
    INPUTSCAN --> Q[Query Planner]
    Q --> ACCESS[Application authorization and allow-listed read-only retrieval]
    ACCESS --> LEX[Lexical and reference search]
    ACCESS --> VEC[Qdrant semantic retrieval]
    ACCESS --> GRAPH[Neo4j graph traversal]
    ACCESS --> GEO[PostGIS spatial queries]
    ACCESS --> TIME[Temporal query service]

    LEX --> FUSION[Evidence and context fusion]
    VEC --> FUSION
    GRAPH --> FUSION
    GEO --> FUSION
    TIME --> FUSION

    FUSION --> SCAN[Per-chunk untrusted-content screening; quarantine flags]
    SCAN --> ASSEMBLE[Typed evidence packet; separate policy, request and evidence]
    ASSEMBLE --> RAILS[Optional local guardrail rails]
    RAILS --> R[Local reasoning / Ollama; no tools or credentials]
    R --> GUARD[Pydantic schema, citation, rights and uncertainty validator]
    GUARD --> API

    CI[Promptfoo local adversarial regression suite] -. release gate .-> API

    subgraph INGEST[Offline-first ingestion and enrichment]
      SRC[Source registry] --> FETCH[Connectors / importers]
      FETCH --> RAW[Immutable raw source archive]
      RAW --> PARSE[Format parsers: OSIS, USFM, XML, TSV, CSV, JSON]
      PARSE --> LABEL[Attach provenance and untrusted-data labels]
      LABEL --> SCAN2[Local prompt-injection screening]
      SCAN2 -->|Flagged or scanner unavailable| QUAR[Mark AI-quarantined; queue review]
      SCAN2 -->|No flag; still untrusted| NORM[Canonical normalization]
      QUAR --> NORM
      NORM --> NER[Entity and event extraction]
      NER --> SANDBOX[Optional no-tool, no-credential model assistance]
      SANDBOX --> REL[Relationship extraction and review candidates]
      REL --> REVIEW[Human review and validation]
      REVIEW --> PUB[Versioned publication]
    end

    PUB --> PG[(PostgreSQL: source, canon, text, claims)]
    PUB --> N4J[(Neo4j: entities and relationships)]
    PUB --> QD[(Qdrant: embeddings)]
    PUB --> GIS[(PostGIS: places and spatial features)]
    PG --> API
    N4J --> API
    QD --> API
    GIS --> API
```

### C1 component responsibilities

  -------------------------------------------------------------------------
  Component               Responsibility          Initial technology
  ----------------------- ----------------------- -------------------------
  Web application         Research workspaces and React, TypeScript
                          visualizations          

  API                     Authentication,         FastAPI
                          validation, query       
                          orchestration           

  Canonical data store    Sources, texts, claims, PostgreSQL
                          reviews, provenance     

  Graph store             Entities, events, typed Neo4j Community
                          relationships           

  Vector store            Passage and evidence    Qdrant
                          embeddings              

  Geospatial store        Coordinates, ancient    PostGIS
                          regions, spatial        
                          uncertainty             

  Local model runtime     Extraction assistance   Ollama
                          and answer drafting     

  Prompt-attack screening Screen untrusted user   Local JailGuard adapter
                           and retrieved content  candidate; validate
                                                  multilingual coverage

  Guardrail orchestration Optional policy rails   NeMo Guardrails

  Adversarial evaluation  Injection regression   Promptfoo (local CI)
                           and release checks     

  Workflow runner         Repeatable ingestion    Python CLI first; Prefect
                          jobs                    later

  Raw archive             Immutable downloaded    Local filesystem /
                          originals and checksums object-store-compatible
                                                  layout
  -------------------------------------------------------------------------

**Recommended initial topology:** one Docker Compose project on a
workstation or local server. Use persistent volumes, local-only network
bindings, scheduled backups and versioned import manifests.

Prompt-injection policy and component guidance is maintained in
`docs/research/LLM_SECURITY.md`. In short, the application trust boundary
and least-privilege retrieval are the security controls; scanners and
guardrail frameworks are defense-in-depth signals, not a guarantee.

------------------------------------------------------------------------

# C2. Knowledge graph ontology and canonical data model

## 2.1 Ontology design rules

1.  Every entity receives a stable, opaque ID. Names are labels, not
    primary keys.
2.  Every relationship has a type, direction, provenance and optional
    temporal validity.
3.  Every source statement is distinguishable from the proposition
    extracted from it.
4.  A verse reference is not assumed to map identically across all
    versification systems.
5.  Dates are represented as uncertain intervals, not forced into exact
    timestamps.
6.  Locations can have competing identifications and uncertainty
    geometries.
7.  Claims can be supported, challenged, qualified or dependent on
    assumptions.
8.  Interpretations are attributed to an author, tradition, publication
    or research group.
9.  The same person or place can have multiple names, transliterations
    and language-specific forms.
10. Every derived record records the pipeline and model version that
    created it.

## 2.2 Core node types

  -----------------------------------------------------------------------
  Domain                  Node labels             Example
  ----------------------- ----------------------- -----------------------
  Textual structure       `Canon`, `Corpus`,      Genesis 1:1; Septuagint
                          `Work`, `Book`,         witness
                          `Chapter`, `Verse`,     
                          `Passage`,              
                          `TextWitness`,          
                          `TextVariant`           

  Linguistics             `Token`, `Lemma`,       Hebrew lemma; Greek
                          `Lexeme`, `MorphForm`,  verb form
                          `Sense`, `Language`,    
                          `LexiconEntry`          

  People                  `Person`, `Group`,      Abraham; Judah
                          `Genealogy`             

  Geography               `Place`, `Region`,      Ur; Canaan
                          `Route`, `GeoAssertion` 

  History                 `Event`, `Period`,      Babylonian exile
                          `Kingdom`, `Polity`,    
                          `Office`, `Ruler`       

  Culture                 `Artifact`, `Practice`, inscription; temple
                          `Institution`, `Law`,   
                          `Building`, `Object`    

  Research                `Claim`, `Hypothesis`,  proposed date of an
                          `Interpretation`,       event
                          `Argument`,             
                          `EvidenceItem`,         
                          `CounterEvidence`       

  Provenance              `Source`,               excavation report
                          `SourceVersion`,        
                          `Dataset`, `Citation`,  
                          `AgentRun`, `Review`    

  Semantics               `Concept`, `Theme`,     covenant; kingdom
                          `Motif`, `Prophecy`,    
                          `FulfillmentProposal`   
  -----------------------------------------------------------------------

## 2.3 Core relationship types

  --------------------------------------------------------------------------------------------
  Relationship                From → To                Important properties
  --------------------------- ------------------------ ---------------------------------------
  `CONTAINS`                  Canon → Work; Work →     order, canon membership
                              Book; Book → Chapter     

  `HAS_VERSE`                 Chapter → Verse          versification system

  `HAS_TOKEN`                 Verse → Token            token order, surface form

  `LEMMA_OF`                  Token → Lemma            morphology, confidence, source

  `HAS_SENSE`                 Lemma → Sense            lexicon, gloss, semantic domain

  `MENTIONS`                  Verse → Entity           mention span, role, extraction status

  `PARTICIPATED_IN`           Person/Group → Event     role, date interval, evidence

  `LOCATED_AT`                Event/Person → Place     time interval, precision, source

  `RULED`                     Person → Kingdom         start/end interval, chronology model

  `PARENT_OF`                 Person → Person          asserted/biological/legal/traditional
                                                       relation

  `RELATED_TO`                Entity → Entity          typed relation; avoid generic use where
                                                       possible

  `PARALLEL_TO`               Passage → Passage        parallel type, alignment method

  `QUOTES_OR_REFERENCES`      Passage → Passage        quotation/allusion/echo, confidence

  `SUPPORTS`                  EvidenceItem → Claim     support type, strength rubric

  `CHALLENGES`                EvidenceItem → Claim     challenge type, strength rubric

  `DEPENDS_ON`                Claim → Assumption       dependency description

  `PROPOSES_FULFILLMENT_OF`   Passage/Interpretation → interpretive tradition, author
                              Prophecy                 

  `ATTESTED_BY`               Entity/Event/Claim →     citation, source location
                              Source                   

  `VALID_DURING`              Assertion → Period       temporal interval
  --------------------------------------------------------------------------------------------

Avoid making `RELATED_TO` the default relationship. Specific
relationship semantics are essential for meaningful graph queries.

## 2.4 Temporal model

Use a reusable temporal assertion structure:

``` json
{
  "start_earliest": -605,
  "start_latest": -597,
  "end_earliest": -539,
  "end_latest": -530,
  "calendar": "proleptic_gregorian",
  "era": "BCE",
  "precision": "range",
  "chronology_model_id": "CHRONOLOGY_MODEL_X",
  "date_basis": "scholarly reconstruction",
  "status": "proposed"
}
```

These numbers are illustrative only. Production dates must be tied to
sources and a named chronology model.

Represent uncertainty explicitly: - Exact date - Year range - Decade /
century range - Relative sequence only - Traditional date - Scholarly
estimate - Unknown

Do not convert BCE dates into ordinary positive years without a
documented convention. Store canonical astronomical year numbering or a
clearly defined BCE/CE representation and convert at the API boundary.

## 2.5 Evidence and contention model

A claim is a proposition that can be assessed. Evidence is a
source-backed observation or argument relevant to it.

Each claim should include: - Claim text and normalized proposition -
Scope and subject - Claim type: textual, historical, chronological,
geographical, linguistic, archaeological, theological - Proponent and
publication - Date asserted and date of source - Supporting evidence -
Counter-evidence - Assumptions and dependencies - Competing hypotheses -
Review state - Separate evaluation dimensions

Do not treat a numeric score as objective truth. Store a documented
rubric, evaluator, date and rationale for each assessment.

Suggested assessment dimensions: 1. Direct textual support 2.
Independent external attestation 3. Archaeological relevance and context
4. Linguistic support 5. Chronological compatibility 6. Source quality
and proximity 7. Scholarly agreement / disagreement 8. Counter-evidence
9. Assumption load 10. Overall unresolved uncertainty

Use categorical values (`strong`, `moderate`, `limited`, `contested`,
`unknown`) plus written rationale. A numeric scale can be added for
sorting, but never presented without the rubric.

## 2.6 Entity identity and naming

Use stable IDs such as: - `PER_01J...` person - `PLC_01J...` place -
`EVT_01J...` event - `CLM_01J...` claim - `SRC_01J...` source -
`REF_GEN_1_1_OSHB` textual reference

Never use a human-readable name as the ID. Keep names, transliterations,
aliases, language, script, source and time validity in separate records.

------------------------------------------------------------------------

# 3. Database architecture and schemas

## 3.1 PostgreSQL: canonical records and provenance

PostgreSQL is the authoritative record for sources, editions, canon
membership, textual references, claims, evidence, chronology models,
reviews and ingestion runs.

### Core SQL schema (starter)

``` sql
CREATE EXTENSION IF NOT EXISTS pgcrypto;
CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE source (
    source_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title TEXT NOT NULL,
    creator TEXT,
    publisher TEXT,
    source_type TEXT NOT NULL,
    canonical_url TEXT,
    publication_date DATE,
    accessed_at TIMESTAMPTZ,
    language_code TEXT,
    license_id UUID,
    attribution_text TEXT,
    usage_status TEXT NOT NULL DEFAULT 'review_required',
    checksum_sha256 TEXT,
    notes TEXT
);

CREATE TABLE source_version (
    source_version_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source_id UUID NOT NULL REFERENCES source(source_id),
    version_label TEXT,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    checksum_sha256 TEXT NOT NULL,
    local_path TEXT,
    format TEXT,
    parser_version TEXT,
    UNIQUE(source_id, checksum_sha256)
);

CREATE TABLE license_registry (
    license_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    license_name TEXT NOT NULL,
    license_url TEXT,
    rights_holder TEXT,
    attribution_required BOOLEAN,
    commercial_use_allowed BOOLEAN,
    redistribution_allowed BOOLEAN,
    derivative_allowed BOOLEAN,
    share_alike BOOLEAN,
    non_commercial BOOLEAN,
    territory_or_scope TEXT,
    reviewed_at DATE,
    legal_notes TEXT,
    status TEXT NOT NULL DEFAULT 'unreviewed'
);

CREATE TABLE canon (
    canon_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    tradition TEXT NOT NULL,
    region_or_communion TEXT,
    version_label TEXT,
    description TEXT
);

CREATE TABLE work (
    work_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    standard_code TEXT NOT NULL UNIQUE,
    canonical_title TEXT NOT NULL,
    original_title TEXT,
    work_type TEXT NOT NULL,
    language_code TEXT,
    source_id UUID REFERENCES source(source_id)
);

CREATE TABLE canon_work (
    canon_id UUID REFERENCES canon(canon_id),
    work_id UUID REFERENCES work(work_id),
    sequence_no INTEGER NOT NULL,
    inclusion_status TEXT NOT NULL,
    PRIMARY KEY(canon_id, work_id)
);

CREATE TABLE text_edition (
    edition_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    work_id UUID REFERENCES work(work_id),
    edition_name TEXT NOT NULL,
    language_code TEXT NOT NULL,
    textual_basis TEXT,
    versification_id TEXT,
    source_version_id UUID REFERENCES source_version(source_version_id),
    license_id UUID REFERENCES license_registry(license_id),
    edition_status TEXT NOT NULL
);

CREATE TABLE passage (
    passage_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    edition_id UUID NOT NULL REFERENCES text_edition(edition_id),
    standard_ref TEXT NOT NULL,
    book_code TEXT NOT NULL,
    chapter_no INTEGER,
    verse_label TEXT,
    passage_type TEXT NOT NULL DEFAULT 'verse',
    text_content TEXT,
    sequence_no BIGINT,
    UNIQUE(edition_id, standard_ref)
);

CREATE TABLE claim (
    claim_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    claim_text TEXT NOT NULL,
    normalized_proposition TEXT,
    claim_type TEXT NOT NULL,
    subject_entity_id TEXT,
    status TEXT NOT NULL DEFAULT 'proposed',
    scope_description TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE evidence_item (
    evidence_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source_version_id UUID REFERENCES source_version(source_version_id),
    evidence_type TEXT NOT NULL,
    citation_locator TEXT,
    excerpt_or_summary TEXT,
    observation_date TEXT,
    relevance_notes TEXT,
    provenance_status TEXT NOT NULL DEFAULT 'unreviewed'
);

CREATE TABLE claim_evidence (
    claim_id UUID REFERENCES claim(claim_id),
    evidence_id UUID REFERENCES evidence_item(evidence_id),
    relation_type TEXT NOT NULL CHECK (relation_type IN
        ('supports','challenges','qualifies','contextualizes')),
    strength_category TEXT,
    rationale TEXT,
    reviewer_id TEXT,
    reviewed_at TIMESTAMPTZ,
    PRIMARY KEY(claim_id, evidence_id, relation_type)
);

CREATE TABLE chronology_model (
    chronology_model_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    author_or_school TEXT,
    description TEXT,
    source_id UUID REFERENCES source(source_id),
    assumptions JSONB NOT NULL DEFAULT '{}'
);

CREATE TABLE temporal_assertion (
    temporal_assertion_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    subject_entity_id TEXT NOT NULL,
    predicate TEXT NOT NULL,
    start_earliest INTEGER,
    start_latest INTEGER,
    end_earliest INTEGER,
    end_latest INTEGER,
    calendar_system TEXT NOT NULL,
    chronology_model_id UUID REFERENCES chronology_model(chronology_model_id),
    precision TEXT NOT NULL,
    rationale TEXT,
    source_id UUID REFERENCES source(source_id),
    status TEXT NOT NULL DEFAULT 'proposed'
);

CREATE TABLE ingestion_run (
    run_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source_version_id UUID REFERENCES source_version(source_version_id),
    pipeline_name TEXT NOT NULL,
    pipeline_version TEXT NOT NULL,
    model_name TEXT,
    model_version TEXT,
    started_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    finished_at TIMESTAMPTZ,
    status TEXT NOT NULL,
    records_read BIGINT DEFAULT 0,
    records_written BIGINT DEFAULT 0,
    error_report_path TEXT
);

CREATE TABLE review (
    review_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    object_type TEXT NOT NULL,
    object_id TEXT NOT NULL,
    reviewer_id TEXT NOT NULL,
    decision TEXT NOT NULL,
    rationale TEXT,
    reviewed_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX passage_ref_idx ON passage(standard_ref);
CREATE INDEX claim_type_idx ON claim(claim_type);
CREATE INDEX evidence_type_idx ON evidence_item(evidence_type);
CREATE INDEX temporal_subject_idx ON temporal_assertion(subject_entity_id);
CREATE INDEX passage_text_fts_idx ON passage
    USING GIN (to_tsvector('simple', coalesce(text_content, '')));
```

**Schema note:** The DDL is a starting point, not a final migration. Add
tenant/workspace controls, row-level security if multiple users are
introduced, temporal range indexes, full-text language configurations
and stricter foreign keys before production.

## 3.2 Neo4j: graph projection

Neo4j stores the connected research view. PostgreSQL remains
authoritative for detailed provenance and source records.

Example constraints:

``` cypher
CREATE CONSTRAINT entity_id IF NOT EXISTS
FOR (e:Entity) REQUIRE e.entity_id IS UNIQUE;

CREATE CONSTRAINT passage_id IF NOT EXISTS
FOR (p:Passage) REQUIRE p.passage_id IS UNIQUE;

CREATE CONSTRAINT claim_id IF NOT EXISTS
FOR (c:Claim) REQUIRE c.claim_id IS UNIQUE;

CREATE INDEX entity_name IF NOT EXISTS
FOR (e:Entity) ON (e.canonical_name);
```

Example graph:

``` cypher
CREATE (abraham:Person {
  entity_id: 'PER_ABRAHAM',
  canonical_name: 'Abraham'
})
CREATE (sarah:Person {
  entity_id: 'PER_SARAH',
  canonical_name: 'Sarah'
})
CREATE (gen12:Passage {
  passage_id: 'REF_GEN_12',
  canonical_ref: 'Genesis 12'
})
CREATE (abraham)-[:SPOUSE_OF {
  assertion_id: 'REL_001',
  provenance_id: 'SRC_ASSERTION_001',
  status: 'textual_assertion'
}]->(sarah)
CREATE (gen12)-[:MENTIONS {
  extraction_status: 'needs_review'
}]->(abraham);
```

The example relationship is illustrative and must be grounded in an
actual cited source record before publication.

## 3.3 Qdrant collections

Start with separate collections or strongly typed payloads for: -
`passage_embeddings` - `source_chunk_embeddings` - `claim_embeddings` -
`interpretation_embeddings`

Payload fields:

``` json
{
  "record_id": "PASSAGE_UUID",
  "record_type": "passage",
  "canon_ids": ["CANON_ID"],
  "work_id": "WORK_ID",
  "language": "en",
  "source_id": "SOURCE_ID",
  "license_status": "approved",
  "historical_period_ids": [],
  "entity_ids": [],
  "embedding_model": "MODEL_NAME",
  "embedding_version": "VERSION",
  "text_hash": "SHA256"
}
```

Never embed or expose a restricted text merely because a local vector
index can technically store it. The licence applies to copies, derived
datasets and potentially embeddings; obtain a documented rights review
for each dataset.

## 3.4 PostGIS: spatial records

Store place identity separately from a proposed geographic
identification.

``` sql
CREATE TABLE place_location (
    location_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entity_id TEXT NOT NULL,
    geometry geometry(Geometry, 4326),
    precision_meters NUMERIC,
    identification_status TEXT NOT NULL,
    date_context TEXT,
    source_id UUID REFERENCES source(source_id),
    rationale TEXT
);

CREATE INDEX place_location_gix
ON place_location USING GIST (geometry);
```

Use points only where the evidence supports point precision. Ancient
regions and disputed boundaries should be polygons, approximate areas or
multiple alternative geometries.

------------------------------------------------------------------------

# C3. Source acquisition, ingestion and enrichment

## 4.1 Ingestion pipeline

``` mermaid
flowchart TD
  A[Source registry and licence gate] --> B[Acquire authorized source]
  B --> C[Store immutable original]
  C --> D[SHA-256 checksum and source version]
  D --> E[Format detection]
  E --> F[Parser: OSIS / USFM / XML / TSV / CSV / JSON]
  F --> G[Canonical reference normalization]
  G --> H[Text and token segmentation]
  H --> I[Entity, event, place and concept extraction]
  I --> J[Relationship and temporal assertion extraction]
  J --> K[Source citation attachment]
  K --> L[Automated quality checks]
  L --> M{Review required?}
  M -->|Yes| N[Human review queue]
  M -->|No| O[Publish approved records]
  N --> O
  O --> P[PostgreSQL]
  O --> Q[Neo4j]
  O --> R[Qdrant]
  O --> S[PostGIS]
  P --> T[Versioned dataset release]
  Q --> T
  R --> T
  S --> T
```

## 4.2 Source classes

1.  Primary biblical textual witnesses and critical editions.
2.  Original-language text and morphology datasets.
3.  Lexicons, grammars and linguistic annotations.
4.  Ancient historical writers and inscriptions.
5.  Archaeological excavation reports and catalogues.
6.  Historical geography and gazetteers.
7.  Scholarly books and journal articles.
8.  Modern reference works and curated datasets.

Do not give all sources equal evidentiary weight. A primary inscription,
a modern scholarly interpretation and an AI-generated summary are
different source classes.

## 4.3 Recommended initial sources

  -----------------------------------------------------------------------
  Source / project        Likely use              Licence / access
                                                  caution
  ----------------------- ----------------------- -----------------------
  STEPBible Data          Word-level Hebrew and   Repository states CC BY
                          Greek data, morphology, 4.0; retain attribution
                          lexicons, names,        and version provenance
                          cross-references,       
                          textual variants        

  Open Scriptures Hebrew  Hebrew text, morphology WLC text public domain;
  Bible                   and linguistic          lemma/morphology data
                          annotations             CC BY 4.0 per project

  ETCBC BHSA              Detailed Hebrew Bible   CC BY-NC 4.0;
                          linguistic and          non-commercial
                          syntactic annotation    restriction means do
                                                  not assume commercial
                                                  reuse

  SBL Greek New Testament Greek New Testament     CC BY 4.0 under its
                          textual base            published licence

  CrossWire SWORD         Discover individual     Module licences vary;
                          Bible modules and       inspect each module; do
                          original source/licence not bulk-convert
                          metadata                restricted modules

  OSIS                    Interchange format for  Format specification,
                          scripture and research  not a text-content
                          texts                   licence

  Public-domain           Readable translation    Verify public-domain
  translations            layer                   status by jurisdiction
                                                  and edition

  Archaeological and      External attestations,  Record item-level
  historical repositories reports and catalogues  rights, terms and
                                                  citation requirements
  -----------------------------------------------------------------------

Useful starting links: - STEPBible data and licence:
https://stepbible.github.io/STEPBible-Data/ - Open Scriptures Hebrew
Bible: https://github.com/openscriptures/morphhb - ETCBC BHSA:
https://github.com/ETCBC/bhsa - SBLGNT licence:
https://sblgnt.com/license/ - CrossWire modules:
https://crosswire.org/sword/modules/ModDisp.jsp?exp=true&modType=Bibles -
CrossWire copyright guidance: https://wiki.crosswire.org/Copyright -
OSIS information: https://www2.crosswire.org/osis/

### Important canon coverage limitation

"Complete" is a product requirement, not a guarantee that one free
source contains every book in every tradition. Canon lists differ, book
ordering and versification differ, and source availability and
redistribution rights vary. The SWORD project, for example, notes that
its current engine does not yet support books beyond the 66
protocanonical books. Therefore, use separate source adapters and a
canon registry. For books not yet available from an approved source,
mark the coverage gap and obtain an authorized source rather than
scraping or importing an unlicensed edition.

## 4.4 Source and licence registry workflow

Every acquired source must have a registry entry before ingestion.

Required fields: - Source ID, title, author/editor, publisher and stable
URL - Source type and language - Edition, version, publication date and
retrieval date - Rights holder and licence name/version/URL -
Attribution statement - Commercial use, redistribution and derivative
permissions - Non-commercial and share-alike conditions - Whether text,
annotations, images and metadata have different rights - Whether
embeddings and derived annotations are permitted or need review -
Geographic/jurisdictional notes - SHA-256 checksum and local archive
path - Approval status and reviewer

Suggested states:
`discovered → metadata_checked → licence_review → approved_for_local_use → approved_for_derivatives → approved_for_redistribution`

A dataset can be approved for private local research but not for
redistribution or commercial use. Model these permissions separately.

## 4.5 Extraction strategy

Use a hybrid extraction pipeline: - Deterministic parsers for
references, verse structure, morphology codes and known identifiers. -
Dictionary and gazetteer matching for known names and places. -
NLP/LLM-assisted extraction for ambiguous entities, events, roles and
relationships. - Human review for disputed identities, chronology,
historical claims and high-impact relationships.

Each extraction record stores: - Source passage or document locator -
Exact supporting text or span - Proposed entity/relationship -
Extraction method and model version - Confidence or review priority -
Validation result - Reviewer and timestamp

Do not merge two people because their names look similar. Entity
resolution should generate candidate matches and reasons; a reviewed
merge should be reversible and logged.

------------------------------------------------------------------------

# C4. Historical Graph RAG and evidence reasoning

## 5.1 Query pipeline

``` mermaid
sequenceDiagram
  participant U as Researcher
  participant API as FastAPI
  participant P as Query Planner
  participant S as Local injection scanner
  participant A as Authorization / query service
  participant V as Qdrant
  participant G as Neo4j
  participant D as PostgreSQL
  participant R as Evidence packet builder
  participant N as Optional NeMo rails
  participant M as Local LLM
  participant O as Output validator
  U->>API: Ask historical question
  API->>S: Scan direct request as untrusted input
  S-->>API: Risk verdict; block or continue
  API->>P: Parse permitted request
  P->>A: Request scoped, allow-listed, read-only retrieval
  A->>V: Semantic retrieval with scope filters
  A->>G: Bounded entity and event traversal
  A->>D: Read source, claim and evidence records
  V-->>R: Candidate passages and chunks (untrusted)
  G-->>R: Connected entities and paths (provenance-tagged)
  D-->>R: Source versions, rights and assessment records
  R->>S: Scan each retrieved item separately
  S-->>R: Quarantine flagged/unscannable items; keep clean verdict as untrusted
  R->>N: Typed packet with policy, request and evidence separated
  N->>M: Bounded evidence only; no tools or credentials
  M-->>O: Structured draft with cited record IDs
  O->>D: Resolve citations and verify rights/status
  O-->>API: Validated answer or rejection/gap report
  API-->>U: Answer, competing views, gaps and sources
```

## 5.2 Retrieval stages

1.  **Intent classification:** historical timeline, identity, geography,
    textual comparison, linguistic question, theological interpretation
    or mixed.
2.  **Entity linking:** map names and aliases to canonical IDs; return
    ambiguity where identity is unresolved.
3.  **Temporal parsing:** normalize date expressions and chronology
    constraints.
4.  **Lexical retrieval:** exact phrase, verse reference, lemma,
    morphology and full-text search.
5.  **Vector retrieval:** semantic similarity over approved passage and
    source chunks.
6.  **Graph expansion:** traverse selected entity types and relation
    types with bounded depth.
7.  **Evidence retrieval:** fetch source records, citation locators,
    counter-evidence and claim dependencies.
8.  **Temporal and spatial validation:** check overlapping date
    intervals, location candidates and chronology model assumptions.
9.  **Evidence packet assembly:** deduplicate, rank and preserve source
    provenance.
10. **Local synthesis:** LLM drafts an answer only from the evidence
    packet.
11. **Citation validation:** every factual assertion must map to
    retrieved records and a usable citation.
12. **Gap report:** identify missing sources, uncertain identities,
    incompatible dates and unresolved alternatives.

### Prompt-injection boundary

Treat direct user input and every retrieved record as untrusted at the
model boundary. Scan user input and retrieved chunks separately; keep
flagged or unscannable chunks out of model context and preserve them for
human review. Assemble typed evidence packets with application policy,
the user request, and source excerpts in separate fields. The model gets
no database credentials, shell, filesystem, network, or write tools.
Retrieval uses application-owned allow-listed, parameterized queries and
server-side permission checks. Validate model output as structured data,
resolve citations against the evidence packet, and route proposed graph
facts through review. A scanner's clean result never grants trust. Use
local Promptfoo adversarial regression tests before changes to prompts,
retrieval, model configuration, or tools. See `docs/research/LLM_SECURITY.md`
for controls and open-source component choices.

## 5.3 Graph traversal rules

-   Default traversal depth: 1--2 hops for normal questions; 3--4 for
    explicit research investigations.
-   Restrict traversal by relationship allowlist, entity type, date
    range and canon.
-   Avoid unconstrained graph expansion.
-   Use graph paths to explain why two records were retrieved.
-   Distinguish direct text mentions from inferred relationships.
-   Rank source quality and relevance separately.
-   Preserve alternative entity matches rather than silently selecting
    one.

Example Cypher query:

``` cypher
MATCH (p:Person {entity_id: $person_id})-[r:PARTICIPATED_IN]->(e:Event)
OPTIONAL MATCH (e)-[:LOCATED_AT]->(place:Place)
OPTIONAL MATCH (v:Passage)-[:MENTIONS]->(p)
RETURN p, r, e, place, collect(DISTINCT v) AS passages
LIMIT 100;
```

## 5.4 Evidence packet format

``` json
{
  "question": "Which rulers and external events overlap the proposed period?",
  "query_scope": {
    "canon_ids": ["selected-canon-id"],
    "chronology_model_ids": ["model-a", "model-b"],
    "date_range": {
      "earliest": -700,
      "latest": -500
    }
  },
  "entities": [],
  "passages": [],
  "historical_sources": [],
  "claims": [],
  "counter_evidence": [],
  "chronology_conflicts": [],
  "location_uncertainties": [],
  "coverage_gaps": [],
  "citation_map": {}
}
```

All dates and identifiers here are illustrative. The evidence packet
should be reproducible and saved for audit.

## 5.5 Answer format

A historical answer should normally contain: 1. Direct answer with a
calibrated statement of what is known. 2. Relevant biblical passages. 3.
Historical and archaeological evidence. 4. Competing chronology or
identification models. 5. Counter-evidence and limitations. 6. What
remains unknown. 7. Source citations and retrieval timestamp.

The system should say "the sources reviewed do not establish this"
rather than "this did not happen" when evidence is absent or incomplete.

------------------------------------------------------------------------

# C5. Application and research workspaces

``` mermaid
flowchart TB
  APP[Aletheia Web App]
  APP --> HOME[Research dashboard]
  APP --> SCRIPT[Scripture explorer]
  APP --> GRAPH[Knowledge graph explorer]
  APP --> TIME[Timeline and chronology]
  APP --> MAP[Historical geography]
  APP --> CLAIM[Claims and evidence]
  APP --> LANG[Original-language workspace]
  APP --> ASSIST[Research assistant]
  APP --> ADMIN[Sources, licences and review]

  SCRIPT --> REF[Canon / edition / versification selector]
  GRAPH --> PATH[Entity paths and relationship details]
  TIME --> MODELS[Compare chronology models]
  MAP --> PLACES[Alternative place identifications]
  CLAIM --> ARG[Supporting and challenging evidence]
  LANG --> MORPH[Token, lemma, morphology and sense]
  ASSIST --> TRACE[Answer trace and citation inspector]
  ADMIN --> AUDIT[Ingestion runs and approval queue]
  ADMIN --> QUARANTINE[Flagged source chunks and scanner review]
```

### Workspace specifications

  -----------------------------------------------------------------------
  Workspace                           MVP capabilities
  ----------------------------------- -----------------------------------
  Research dashboard                  Recent investigations, coverage
                                      status, ingestion health

  Scripture explorer                  Canon, edition, verse, parallel
                                      text, source attribution

  Graph explorer                      Search entity, expand neighbors,
                                      filter by relationship and period

  Timeline                            Events, date ranges, reigns,
                                      chronology model comparison

  Map                                 Place candidates, uncertainty
                                      areas, routes and event locations

  Claims and evidence                 Claim detail, support/challenge,
                                      assumptions and reviews

  Original language                   Token, lemma, morphology, lexicon
                                      and translation alignment

  Research assistant                  Natural-language query, evidence
                                      packet, citations and gap report

  Source administration               Licence status, source versions,
                                      checksums and import logs
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 6. Local deployment and infrastructure

## 6.1 Recommended stack

  -----------------------------------------------------------------------
  Layer                   Selection               Reason
  ----------------------- ----------------------- -----------------------
  Frontend                React + TypeScript +    Local SPA and mature
                          Vite                    ecosystem

  UI styling              Tailwind CSS            Fast consistent
                                                  interface

  Graph UI                Cytoscape.js            Relationship
                                                  exploration

  Maps                    Leaflet                 Open-source mapping

  API                     Python + FastAPI        NLP and data
                                                  engineering ecosystem

  Graph                   Neo4j Community Edition Property graph and
                                                  Cypher

  Relational              PostgreSQL              Authoritative metadata
                                                  and evidence

  Spatial                 PostGIS                 Geographic data

  Vector                  Qdrant                  Local semantic
                                                  retrieval

  LLM runtime             Ollama                  Local model execution

  Workflow                Python CLI initially;   Repeatable pipelines
                          Prefect later           

  Packaging               Docker Compose          Reproducible local
                                                  deployment
  -----------------------------------------------------------------------

### Local-only security defaults

-   Bind database ports to localhost or an internal Docker network only.
-   Do not expose Neo4j, PostgreSQL or Qdrant directly to the LAN unless
    explicitly configured.
-   Store secrets in environment files excluded from version control.
-   Use separate read/write database credentials for API and ingestion.
-   Back up PostgreSQL, Neo4j, Qdrant and the raw source archive.
-   Record model name, version and quantization for each inference run.
-   Provide a no-LLM mode for text and graph search.
-   Keep an audit trail for entity merges, claim edits and evidence
    reviews.

## 6.2 Hardware profiles

  -----------------------------------------------------------------------
  Profile                 Suggested resources     Use
  ----------------------- ----------------------- -----------------------
  Development             16 GB RAM, 4+ CPU       Data model, text
                          cores, SSD              ingestion, small models

  Comfortable local       32 GB RAM, 8+ CPU       Multiple databases and
  research                cores, NVMe SSD         local embeddings

  Larger local AI         64 GB RAM or more; GPU  Larger multilingual
                          VRAM based on model     models and batch
                          size                    extraction
  -----------------------------------------------------------------------

Exact model feasibility depends on parameter count, quantization,
context length and concurrent workload. Start with a small multilingual
embedding model and a modest instruction model; benchmark with Hebrew,
Aramaic, Greek and English before choosing production models.

## 6.3 Example Docker Compose topology

``` yaml
services:
  postgres:
    image: postgis/postgis:latest
    environment:
      POSTGRES_DB: aletheia
      POSTGRES_USER: aletheia
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    ports:
      - "127.0.0.1:5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  neo4j:
    image: neo4j:community
    environment:
      NEO4J_AUTH: neo4j/${NEO4J_PASSWORD}
    ports:
      - "127.0.0.1:7474:7474"
      - "127.0.0.1:7687:7687"
    volumes:
      - neo4j_data:/data

  qdrant:
    image: qdrant/qdrant:latest
    ports:
      - "127.0.0.1:6333:6333"
    volumes:
      - qdrant_data:/qdrant/storage

  ollama:
    image: ollama/ollama:latest
    ports:
      - "127.0.0.1:11434:11434"
    volumes:
      - ollama_data:/root/.ollama

volumes:
  postgres_data:
  neo4j_data:
  qdrant_data:
  ollama_data:
```

For reproducibility, pin tested image versions or digests before use.
The `latest` tags above are illustrative development placeholders, not
production pinning. Add health checks, backups, resource limits and a
reverse proxy only when needed. Keep credentials in a local `.env` file
and never commit it.

------------------------------------------------------------------------

# 7. Canon and textual coverage strategy

## 7.1 Canon is a model, not a fixed list

Create independent canon profiles. A profile records: - Tradition or
community - Book membership and order - Alternative book names -
Additions and appendices - Textual basis and source edition -
Versification scheme - Coverage and licence status

Do not assume all traditions have a single universally agreed list or
order. Record the source used for each canon profile and mark disputed
or community-specific cases.

## 7.2 Textual layers

Keep distinct records for: - Hebrew Bible textual traditions and
witnesses - Greek Septuagint traditions and editions - Samaritan
Pentateuch where sourced - Aramaic biblical texts where applicable - New
Testament Greek editions and manuscript variants - Latin Vulgate
traditions - Syriac and other ancient versions - Modern translations

A translation is not the same object as a manuscript witness. A critical
edition is not a manuscript. A versification scheme is not the text
itself.

## 7.3 Coverage dashboard

For each canon and language, track: - Books expected - Books sourced -
Books licensed for local storage - Books licensed for derivative
annotations - Books licensed for redistribution - Original-language
coverage - Morphology coverage - Textual variant coverage - Validation
status

The product can be structurally complete while some text layers remain
marked `not_yet_sourced` or `permission_required`.

------------------------------------------------------------------------

# 8. MVP implementation plan

## Phase 0 --- Foundation and rights review (Week 1)

Deliverables: - Repository and Docker Compose skeleton - Source registry
and licence schema - Canon registry - Initial source selection and legal
review - Stable ID and reference conventions - ADRs (architecture
decision records)

Exit criteria: - Every imported source has a registry record. - No
unapproved text is ingested. - Canon and versification are separate
concepts.

## Phase 1 --- Scripture and text model (Weeks 2--3)

Deliverables: - PostgreSQL schema and migrations - Import one
public-domain English translation - Import an approved Hebrew text and
Greek NT dataset - Verse and token segmentation - Reference
normalization - Basic scripture explorer

Exit criteria: - Every passage maps to an edition and versification
system. - Text can be traced to source version and checksum. - Import is
repeatable and idempotent.

## Phase 2 --- Core graph (Weeks 4--5)

Deliverables: - Neo4j constraints and graph projection - People, places,
events and kingdom entity types - Mention extraction and entity
candidate matching - Human review queue - Basic graph explorer

Exit criteria: - A verse can link to reviewed entities. - Every edge has
provenance and review state. - Entity merges are auditable and
reversible.

## Phase 3 --- Historical model (Weeks 6--7)

Deliverables: - Event and period schema - Temporal assertions and
chronology models - Place gazetteer and PostGIS integration - Timeline
and map workspaces - Competing date ranges

Exit criteria: - One event can have multiple date hypotheses. - Place
identification can be uncertain or disputed. - No event date is
presented without its source and model.

## Phase 4 --- Graph RAG (Weeks 8--9)

Deliverables: - Qdrant embeddings for approved passages and sources -
Local embedding and LLM runtime - Query planner - Bounded graph
traversal - Evidence packet and citation validation - Research assistant
interface

Exit criteria: - Every answer has traceable evidence. - Unsupported
assertions are flagged. - Retrieval is reproducible from saved query
scope and dataset versions.

## Phase 5 --- Historical research MVP (Weeks 10--12)

Deliverables: - Claims and evidence workspace - Support/challenge
relationship model - Coverage gap reports - Chronology comparison -
Backup and restore tests - User documentation

Exit criteria: - A researcher can investigate a historical question
end-to-end. - Competing hypotheses remain visible. - Source and licence
status is inspectable. - The system can report unknowns without
inventing conclusions.

**Schedule note:** These are indicative estimates for a focused
implementation. Dataset acquisition, rights review, quality assurance
and historical curation may take longer than software development.

------------------------------------------------------------------------

# 9. MVP acceptance tests

  -----------------------------------------------------------------------
  Test                                Expected result
  ----------------------------------- -----------------------------------
  Import the same source twice        No duplicate passages or entities

  Import a new edition                New edition records; prior text
                                      remains immutable

  Compare two canons                  Book membership/order differences
                                      visible

  Query an entity alias               Candidate entity returned with
                                      alias provenance

  Query an uncertain place            Multiple identifications remain
                                      visible

  Query an event date                 Date range and chronology model
                                      shown

  Add counter-evidence                Claim view displays both support
                                      and challenge

  Ask a historical question           Answer includes evidence and
                                      citations

  Remove a source permission          Restricted content is excluded from
                                      downstream output

  Rebuild embeddings                  Model/version and source hashes
                                      recorded

  Restore backup                      Graph, relational, vector and raw
                                      data reconcile
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 10. Repository structure

``` text
aletheia/
├── apps/
│   └── web/
├── services/
│   ├── api/
│   ├── query-planner/
│   ├── graph-rag/
│   └── ingestion/
├── packages/
│   ├── ontology/
│   ├── references/
│   ├── provenance/
│   └── shared-types/
├── data/
│   ├── raw/
│   ├── staging/
│   ├── processed/
│   └── manifests/
├── db/
│   ├── postgres/
│   ├── neo4j/
│   ├── qdrant/
│   └── migrations/
├── models/
│   ├── manifests/
│   └── evaluation/
├── pipelines/
│   ├── scripture/
│   ├── linguistic/
│   ├── entities/
│   ├── chronology/
│   └── evidence/
├── tests/
│   ├── ingestion/
│   ├── graph/
│   ├── rag/
│   └── licensing/
├── infra/
│   └── docker/
└── docs/
    ├── C1-master-architecture.md
    ├── C2-ontology.md
    ├── C3-ingestion.md
    ├── C4-graph-rag.md
    ├── C5-application.md
    ├── source-register.md
    └── decisions/
```

------------------------------------------------------------------------

# 11. Key architecture decisions (ADRs)

  -----------------------------------------------------------------------
  ID                      Decision                Reason
  ----------------------- ----------------------- -----------------------
  ADR-001                 PostgreSQL is           Reliable constraints,
                          authoritative for       audit and transactions
                          provenance and claims   

  ADR-002                 Neo4j is the            Efficient typed graph
                          relationship projection traversal

  ADR-003                 Qdrant is separate from Independent embedding
                          graph storage           lifecycle and retrieval

  ADR-004                 Canon and versification Avoid false equivalence
                          are independent         between traditions

  ADR-005                 Temporal facts are      Preserve uncertainty
                          interval assertions     and competing
                                                  chronologies

  ADR-006                 Evidence and claim are  Prevent source
                          separate records        statements from
                                                  becoming unqualified
                                                  facts

  ADR-007                 Local model inference   Privacy and local-first
                          by default              requirement

  ADR-008                 Human review for        LLM extraction is
                          high-impact historical  fallible
                          assertions              

  ADR-009                 Every dataset is        Reproducibility
                          versioned and           
                          checksummed             

  ADR-010                 Licence checks occur    Rights compliance
                          before ingestion and    
                          publication             
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 12. Principal risks and mitigations

  -----------------------------------------------------------------------
  Risk                                Mitigation
  ----------------------------------- -----------------------------------
  Incompatible canon and verse        Canon-specific versification
  numbering                           mappings

  Copyright restrictions              Item-level licence registry and
                                      publication gate

  False entity merges                 Candidate matching plus human
                                      approval

  AI-generated historical certainty   Separate claims, evidence and
                                      hypotheses

  Chronology disagreement             Multiple named chronology models

  Uncertain ancient geography         Alternative place identifications
                                      and geometry precision

  Vector retrieval returning          Hybrid lexical, semantic and graph
  irrelevant passages                 retrieval

  Database drift                      PostgreSQL authority, versioned
                                      projections and reconciliation jobs

  Local model limitations             Benchmark multilingual tasks;
                                      no-LLM fallback

  Excessive graph growth              Typed traversal, depth limits and
                                      query budgets
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 13. Recommended implementation order

Build the foundation in this order:

1.  Canon registry, source registry and licence gate.
2.  Stable passage references and textual edition model.
3.  PostgreSQL provenance and evidence schema.
4.  Neo4j ontology and graph projection.
5.  People, places and event extraction with review.
6.  Temporal assertion and geography models.
7.  Qdrant semantic retrieval.
8.  Local Graph RAG and citation validation.
9.  Research workspaces and historical reports.
10. Broader canon, manuscript and external-source expansion.

Do not start with a large language model or a giant graph import. Start
with canonical identifiers, source rights, provenance and repeatable
ingestion. Those decisions determine whether the eventual knowledge base
is trustworthy.

## 14. Official technical and data references

-   [STEPBible Data repository and CC BY 4.0
    terms](https://stepbible.github.io/STEPBible-Data/)
-   [Open Scriptures Hebrew
    Bible](https://github.com/openscriptures/morphhb)
-   [ETCBC BHSA dataset](https://github.com/ETCBC/bhsa)
-   [SBL Greek New Testament licence](https://sblgnt.com/license/)
-   [CrossWire Bible
    modules](https://crosswire.org/sword/modules/ModDisp.jsp?exp=true&modType=Bibles)
-   [CrossWire copyright guidance](https://wiki.crosswire.org/Copyright)
-   [OSIS format](https://www2.crosswire.org/osis/)
-   [Neo4j operations
    manual](https://neo4j.com/docs/operations-manual/current/introduction/)
-   [Qdrant repository and licence](https://github.com/qdrant/qdrant)
-   [PostgreSQL licence](https://www.postgresql.org/about/licence/)
-   [Ollama repository and licence](https://github.com/ollama/ollama)

------------------------------------------------------------------------

## Final product definition

**Aletheia is a source-grounded, temporal and multilingual
knowledge graph for reconstructing the biblical world.**

Its defining capability is not simply finding related verses. It is
connecting texts to people, places, events, historical sources,
languages, claims and competing explanations, then showing exactly why a
conclusion is supported, disputed or still unknown.
