# BTA: Block to Artifact Specification

Version: 0.1.0
Status: draft, executable enough to criticize

## 1. Purpose

BTA describes how a mind turns blocks into an artifact through a beamline and leaves proof of search.

It exists because most creative/project workflows confuse three different things:

1. the raw material;
2. the search process;
3. the final artifact.

When those collapse into one narrative, nobody can tell whether value came from the idea, the feedback, the labor, the distribution network, or the mythology applied after the fact. Markets enjoy that confusion. People less so.

## 2. Objects

### 2.1 Block

A block is an input unit with provenance and a bounded claim.

A block may be:

- a text, transcript, dataset, image set, codebase, design, memo, thread, interview, measurement, or prior artifact;
- human-created, machine-generated, observed, purchased, scraped, or contributed;
- public, private, licensed, embargoed, or synthetic.

A block MUST state:

- `id`
- `title`
- `source_uri` or `source_note`
- `provenance`
- `rights`
- `claims`
- `known_limits`

A block SHOULD state:

- hash/checksum;
- author/contributor;
- creation time;
- trust level;
- intended use;
- exclusion criteria.

### 2.2 Mind

A mind is a system that creates and runs a beamline.

A mind MUST define:

- the artifact target;
- the required block types;
- the search strategy;
- the feedback policy;
- the collapse criteria;
- its subminds, if any.

A mind is allowed to contain subminds. A submind is not decorative delegation. It exists when a part of the beamline requires a distinct viewpoint, toolchain, evidence standard, or failure mode.

Common subminds:

- Scout: finds blocks.
- Archivist: normalizes/provenances blocks.
- Critic: produces negative feedback.
- Builder: creates candidate artifacts.
- Red-team: attacks assumptions.
- Distributor: maps audience/platform constraints.
- Auditor: checks proof of search and rights.
- Measurer: defines outcome metrics.

### 2.3 Beamline

A beamline is the ordered process that transforms blocks into artifact candidates and records the search.

A beamline MUST include phases:

1. intake;
2. normalization;
3. synthesis;
4. negative feedback;
5. revision;
6. collapse;
7. artifact publication.

Each phase SHOULD emit receipts.

### 2.4 Proof of Search

Proof of search is the evidence that the artifact was selected through a real process rather than narrated into inevitability afterward.

Proof of search SHOULD include:

- input block list;
- candidate list;
- critique receipts;
- failed paths;
- selection criteria;
- version history;
- contributor actions;
- automated run logs;
- metrics before and after interventions.

### 2.5 Artifact

An artifact is a crystallized view of a collection of blocks collapsed from a beamline proof of search.

An artifact MUST link to:

- source blocks;
- the mind definition;
- the beamline run;
- proof-of-search receipts;
- collapse decision.

An artifact can be a repo, essay, film, token launch, dataset, product, game, music release, evidence bundle, protocol, or other publishable object.

## 3. BTA lifecycle

### Step 0: Artifact intent

Write the target artifact before gathering too much material.

Bad:

> We are exploring creator economies.

Better:

> We will produce a public launch kit for a creator coin whose rewards map negative feedback contributions between t=0 and t=1.

### Step 1: Block intake

Collect blocks with provenance and limits. If a block cannot be described, it cannot be trusted. If it cannot be trusted, it can still be used, but only with the distrust attached.

### Step 2: Mind design

Define the mind and subminds. The mind is responsible for beamline shape, not omniscience.

### Step 3: Beamline execution

Run candidates through explicit transformations and critique loops. Negative feedback is not a mood. It is an input stream.

### Step 4: Collapse

Collapse when the selection criteria are met, exhausted, or deliberately changed. Log which one happened.

### Step 5: Artifact manifest

Publish the artifact with a manifest tying it back to blocks and receipts.

## 4. Failure modes

### Decorative beamline

A diagram exists, but no receipts exist. This is theater.

### Artifact without block provenance

The final object exists, but nobody can say what it was built from. Sometimes acceptable for art. Not acceptable for claims.

### Feedback laundering

The mind records praise and ignores negative feedback. This is how a pyramid becomes a scheme instead of a search engine.

### Submind cosplay

Multiple agents are named but share the same prompt, evidence, and incentives. This adds ceremony, not cognition.

### Collapse after the fact

The artifact is chosen first; criteria are written later. Common. Lethal.

## 5. Minimal compliance checklist

A BTA run is minimally valid if it has:

- at least one block manifest;
- one mind manifest;
- one beamline manifest;
- one artifact manifest;
- at least one proof-of-search receipt;
- a collapse decision explaining why this artifact, not merely that an artifact exists.

## 6. Non-goals

BTA does not require blockchain, tokens, agents, or public publishing.

Those are optional infrastructure layers. The protocol is block → search → artifact. Everything else is scaffolding, useful until it starts pretending to be the building.
