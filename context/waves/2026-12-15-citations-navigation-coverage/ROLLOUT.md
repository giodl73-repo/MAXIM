# Citation rollout ledger

## Baseline

The [route inventory](CORPUS-BASELINE.tsv) freezes the 2,485 numbered guide
routes in the local navigation build from base `6d04a80c` with the pilot
changes. All 2,485 were present in the MkDocs search index. At that checkpoint,
26 guides rendered inline citation links with generated reference entries.
The original audit's 1,060 legacy heading matches included internal
cross-references and topic headings. Use the current source queue to locate
candidate bibliography sections.

The queue recognizes conventional bibliography headings, including
“Recommended Reading” and “References / Further Reading,” and skips internal
cross-reference headings. An empty source field means the audit detected no
matching heading. Sources embedded in prose or tables still need manual review.

Reproduce the counts from a local site build with
`python tools/audit-guide-citations.py --site <built-site> --output coverage.json --source-queue source-queue.tsv`.
The TSV lists every guide awaiting inline citations and links directly to
candidate bibliography sections where available. Open the section and verify
the passage against the claim before promoting its source to the shared bibliography.
Compare the report's route set with the frozen inventory and record additions
or retirements separately. Link records for newly reviewed guides here.
The [pilot ledger](PILOT.md) holds the first 26 records.

## First rollout module · Applied Statistics

All six guides now have sourced drafts, including two in the pilot. The four
records below document the first pass outside the pilot. Codex assembled the
evidence on 2026-12-15 against `6d04a80c`. Independent claim checks, complete
example execution where applicable, and reader checks remain open.

| Guide | Evidence and correction | Reader check | Open claims |
| --- | --- | --- | --- |
| [Experimental Design](../../../statistics-applied/01-EXPERIMENTAL-DESIGN.md) | Identified the two-sided planning formula as a normal approximation, stated equal allocation and common variance, and recalculated sample sizes. [Dalgaard, §9.1.2](https://faculty.stat.ucla.edu/vlew/stat130/WEEK7/dalgaard9.pdf#page=4). | Recompute the required per-arm size at effect size 0.5, power 0.8, and alpha 0.05. The worked value is 63 after rounding upward. | Check the cluster, factorial, and sequential designs and the software outputs cited in those sections. |
| [A/B Testing](../../../statistics-applied/02-AB-TESTING.md) | Corrected the CUPED authors and the variance interpretation at correlation 0.7. Explained why judging a 48:52 split requires the sample size and allocation design. [Deng et al., §3](https://exp-platform.com/cuped/) · [Fabijan et al.](https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/). | Compute the adjustment's remaining variance and reduction for correlation 0.7. The worked values are 51% remaining and 49% reduction. | Verify sequential testing, interference, and quantitative examples. |
| [Bayesian Practice](../../../statistics-applied/04-BAYESIAN-PRACTICE.md) | Scoped rank-normalized R̂ and bulk and tail effective sample size to diagnostics and distinguished threshold advice from demonstrated convergence. [Vehtari et al., §§3–4](https://arxiv.org/abs/1903.08008). | Explain why bulk ESS cannot answer whether tail quantiles have small Monte Carlo error. | Run the Stan and PyMC examples in pinned environments and check the prior, model comparison, and interpretation examples. |
| [Reliability and SPC](../../../statistics-applied/05-RELIABILITY-SPC.md) | Separated the mathematical Weibull hazard trend from an inferred physical mechanism. [NIST/SEMATECH, §8.1.6.2](https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm). | Compute the cumulative failure probability at the scale parameter. For any positive shape, it is \(1-e^{-1}\), about 63.2%. | Verify availability assumptions, the SPC constants, and the acceptance-sampling examples. |

## Second rollout module · Database Systems

All ten guides have sourced drafts. Codex assembled the evidence on 2026-12-15
against `6d04a80c`. Product-specific claims below use PostgreSQL 18 unless
otherwise stated. The review remains open for other engines' claims,
independent checks, reader checks, and runnable examples.

The citation renderer and PROOF export preserved all ten guides' citation
keys. The backfill passed ten literal round trips, eleven MDCROP views, and
FLETCH registry validation with zero findings. For modules without a local
PROOF config, the backfill now passes the root config explicitly. The storage
guide's revised tree diagram also passes that check.

| Guide | Claim checked | Reader check or remaining example |
| --- | --- | --- |
| [Overview](../../../database-systems/00-OVERVIEW.md) | Clarified SQLite's one-writer architecture and WAL snapshots. [SQLite isolation](https://sqlite.org/isolation.html). | Ran two connections against SQLite 3.49.1. The older WAL-mode reader kept its snapshot, its later write failed with `SQLITE_BUSY_SNAPSHOT`, and a new read saw the committed change. |
| [Storage Engines](../../../database-systems/01-STORAGE-ENGINES.md) | Scoped amplification to workload and compaction policy. [RocksDB compaction](https://github.com/facebook/rocksdb/wiki/Compaction). | Explain how changing policy trades rewrite work for read or space amplification. Numerical examples remain open. |
| [Indexing](../../../database-systems/02-INDEXING.md) | Added the skip-scan exception to a missing leading condition and scoped it to a planner decision. [PostgreSQL §11.3](https://www.postgresql.org/docs/18/indexes-multicolumn.html). | Compare plans for a leading-column predicate and a later-column predicate. Execution pending. |
| [Query Processing](../../../database-systems/03-QUERY-PROCESSING.md) | Distinguished an estimated plan from `EXPLAIN ANALYZE`, which executes the statement. [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/18/sql-explain.html). | Identify estimated and actual rows and loops from an example plan. |
| [Transactions and MVCC](../../../database-systems/04-TRANSACTIONS-MVCC.md) | Distinguished plain snapshot reads from explicit locks and writer conflicts. [PostgreSQL §13.1](https://www.postgresql.org/docs/18/mvcc-intro.html) · [§13.3](https://www.postgresql.org/docs/18/explicit-locking.html). | Predict whether an update to the same row can wait while another transaction holds a row lock. |
| [Isolation Levels](../../../database-systems/05-ISOLATION-LEVELS.md) | Scoped statement snapshots and visibility of a transaction's own writes to PostgreSQL Read Committed. [PostgreSQL §13.2.1](https://www.postgresql.org/docs/18/transaction-iso.html#XACT-READ-COMMITTED). | Explain how two identical selects can return different committed values. |
| [WAL and Recovery](../../../database-systems/06-WAL-AND-RECOVERY.md) | Distinguished synchronous local flush, group commit, and the loss window with asynchronous commit. [PostgreSQL §19.5](https://www.postgresql.org/docs/18/runtime-config-wal.html) · [§28.5](https://www.postgresql.org/docs/18/wal-configuration.html). | Explain why client acknowledgment can precede durability. Recovery procedures remain open. |
| [Replication](../../../database-systems/07-REPLICATION.md) | Distinguished standby receipt and filesystem write, durable WAL flush, and replay, and scoped failover guarantees to promotion policy. [PostgreSQL §19.5](https://www.postgresql.org/docs/18/runtime-config-wal.html) · [§19.6](https://www.postgresql.org/docs/18/runtime-config-replication.html). | Identify the mode that waits for visibility on an acknowledging standby. |
| [Sharding and Partitioning](../../../database-systems/08-SHARDING-PARTITIONING.md) | Explained partition pruning without implying cross-server placement. [PostgreSQL §5.12.4](https://www.postgresql.org/docs/18/ddl-partitioning.html#DDL-PARTITION-PRUNING). | Predict which partitions match a bounded date range. Distributed transaction examples remain open. |
| [Distributed SQL](../../../database-systems/09-DISTRIBUTED-SQL.md) | Scoped the CAP result to a read/write object, atomic consistency, and responses from non-failing nodes. [Gilbert and Lynch, §§2–3](https://www.comp.nus.edu.sg/~gilbert/pubs/BrewersConjecture-SigAct.pdf). | Explain why the result gives neither a SQL isolation level nor an availability percentage. |

## Third rollout module · Distributed Systems

All eleven guides have sourced drafts. Local MkDocs rendering resolved each
citation link and bibliography entry. PROOF preserved the citation keys and
passed eleven literal round trips. Twelve MDCROP views and FLETCH registry
validation passed with zero findings. Independent claim review, runnable
examples, reader checks, and deployment verification remain open.

A full local MkDocs build rendered citations on 51 of 2,485 numbered guides,
up 25 from the frozen baseline. Every numbered route was present in the MkDocs
search index. No numbered routes were added or retired, and no baseline guide
lost its citations. The current source queue supersedes the earlier
legacy heading count.

| Guide | Claim checked |
| --- | --- |
| [Overview](../../../distributed-systems/00-OVERVIEW.md) | Compared Dynamo’s failure tradeoff with Spanner’s external consistency. |
| [CAP Theorem](../../../distributed-systems/01-CAP-THEOREM.md) | Scoped the availability requirement to requests received by non-failing nodes. |
| [Consistency Models](../../../distributed-systems/02-CONSISTENCY-MODELS.md) | Defined linearizability through a legal sequential ordering that preserves real-time precedence. |
| [Consensus](../../../distributed-systems/03-CONSENSUS.md) | Credited both Raft paper authors and sourced the protocol decomposition. |
| [Replication](../../../distributed-systems/04-REPLICATION.md) | Scoped quorum overlap to a fixed replica set and explained temporary replicas in sloppy quorum. |
| [Distributed Transactions](../../../distributed-systems/05-DISTRIBUTED-TXN.md) | Explained when two-phase commit can block and qualified Spanner’s availability. |
| [Distributed Databases](../../../distributed-systems/06-DISTRIBUTED-DB.md) | Explained the role of clock uncertainty and commit wait. |
| [Message Queues](../../../distributed-systems/07-MESSAGE-QUEUES.md) | Scoped Kafka’s exact-once processing guarantee to its transaction boundary and explained the external sink requirement. |
| [Microservices](../../../distributed-systems/08-MICROSERVICES.md) | Explained why retries at multiple layers can amplify load. |
| [Observability](../../../distributed-systems/09-OBSERVABILITY.md) | Identified the W3C headers for propagating trace context. |
| [Consensus Theory](../../../distributed-systems/10-CONSENSUS-THEORY.md) | Stated the FLP guarantee in terms of an admissible nonterminating execution. |

## Fourth rollout module · AI Engineering

All ten guides now have sourced drafts. The overview and Agents were already
included in the pilot. Codex assembled evidence for the other eight against
`6d04a80c` on 2026-12-15. All ten rendered inline links and bibliography entries
through MkDocs. PROOF passed ten literal round trips, MDCROP passed eleven
views, and FLETCH found zero registry findings. The full-site audit measured
59 numbered guides with inline citations and all 2,485 numbered guides indexed.
Its source queue has 2,426 unique routes awaiting inline citations and links
to candidate reference sections in 138 of them. Independent checks, reader
tasks, and versioned example runs remain open.

| Guide | Claim checked | Reader task |
| --- | --- | --- |
| [LLM Concepts](../../../ai-engineering/01-LLM-CONCEPTS.md) | Described how the original RAG architecture used a retrievable index. | Distinguish missing evidence from an answer that ignores evidence. |
| [Evals and Harness](../../../ai-engineering/02-EVALS-HARNESS.md) | Explained position bias in model judging. | Explain why a preference that reverses when answers swap needs investigation. |
| [Orchestration](../../../ai-engineering/03-ORCHESTRATION.md) | Supported using direct calls for a fixed workflow and evaluating added complexity. | Identify the requirement that would justify adding a stateful framework. |
| [Safety](../../../ai-engineering/05-SAFETY.md) | Scoped NIST's profile as voluntary and placed evaluation in the deployment lifecycle. | Identify which tests to repeat after a deployment change. |
| [Fine-Tuning](../../../ai-engineering/06-FINE-TUNING.md) | Distinguished a frozen base weight from a learned low-rank update. | Predict how raising rank changes the number of trained parameters. |
| [Multimodal](../../../ai-engineering/07-MULTIMODAL.md) | Sourced the role of label prompts in CLIP zero-shot classification. | Explain how changing the candidate labels affects classification. |
| [Inference and Deployment](../../../ai-engineering/08-INFERENCE-DEPLOYMENT.md) | Distinguished reduced memory transfers from reduced arithmetic complexity in FlashAttention. | Explain why exact attention can run faster without changing quadratic arithmetic complexity. |
| [Vector Databases](../../../ai-engineering/09-VECTOR-DATABASES.md) | Scoped pgvector's iterative scans to approximate index filtering and scan limits. | Explain why an approximate scan can return fewer results than requested even when enough matching rows exist. |

## Fifth rollout module · Rust Language

The first four sourced drafts reuse the guides' Primary Sources lists.
Codex checked the cited passages and ran minimal examples with
`rustc 1.95.0 --edition=2024` on Windows. All four citations rendered.
The module passed 21 literal round trips, 22 MDCROP views, and FLETCH
registry validation with zero findings. Independent review, external reader
tasks, and execution of the guides' other examples remain open.

| Guide | Claim checked | Observed result |
| --- | --- | --- |
| [Bindings and Types](../../../rust-language/02-BINDINGS-TYPES-AND-INFERENCE.md) | Shadowing can bind the name to a different type. | Shadowed an integer with its string representation. The program compiled and its assertion passed. |
| [Ownership, Moves, Copy, and Drop](../../../rust-language/03-OWNERSHIP-MOVES-COPY-AND-DROP.md) | Assignment copies a value whose type implements `Copy`, leaving the original usable. | Assigned a `u32` and read both bindings afterward. The assertion passed. |
| [Borrowing and Lifetimes](../../../rust-language/04-BORROWING-REFERENCES-AND-LIFETIMES.md) | A shared borrow can end after its last use. | Read a shared borrow, then acquired a mutable borrow within the same block. Both assertions passed. |
| [Structs, Enums, and Match](../../../rust-language/05-STRUCTS-ENUMS-PATTERNS-AND-MATCH.md) | `match` requires exhaustiveness. | Matching `Some` without handling `None` was rejected with `E0004`. |

The other 17 guides now have sourced drafts. All 21 rendered inline citation
links and bibliography entries, bringing Markdown-renderer coverage to 80
numbered guides. The latest full-site audit measured 59 before Rust Language.
All 21 Rust exports passed again after the revisions. With Rust 1.95.0 in
edition 2024, runtime assertions passed for dispatch, macro rule order,
iterator laziness, UTF-8 slicing, `RefCell` borrowing, and scoped threads.
`rustdoc --edition=2024 --test` accepted the `no_run` and `compile_fail`
examples. Independent review and external reader checks remain open.

| Guide and section | Claim checked | Source |
| --- | --- | --- |
| [00 · Version Posture](../../../rust-language/00-OVERVIEW.md) | A Rust edition changes the language rules for an individual crate. Crates using different editions can still be linked as dependencies in the same program. | [What Are Editions?](https://doc.rust-lang.org/edition-guide/editions/index.html) |
| [01 · Layer 2: cargo — The Build Tool You Live In](../../../rust-language/01-TOOLCHAIN-AND-WORKFLOW.md) | A Cargo workspace shares a lockfile and, by default, a build output directory across its member packages. | [Workspaces](https://doc.rust-lang.org/cargo/reference/workspaces.html) |
| [06 · Associated Types vs Generic Parameters](../../../rust-language/06-TRAITS-GENERICS-AND-ASSOCIATED-ITEMS.md) | An implementation supplies the associated types required by its trait. Generic parameters on the trait instead form part of the trait being implemented. | [Traits](https://doc.rust-lang.org/reference/items/traits.html#associated-items) |
| [07 · Dynamic Dispatch: Trait Objects (`dyn`)](../../../rust-language/07-DISPATCH-TRAIT-OBJECTS-AND-IMPL-TRAIT.md) | A pointer to a trait object carries a pointer to the underlying value and a vtable used for dynamic method dispatch. | [Trait Object Types](https://doc.rust-lang.org/reference/types/trait-object.html) |
| [08 · The Three Traits and Why They Form a Hierarchy](../../../rust-language/08-CLOSURES-FUNCTION-TRAITS-AND-CALLABLES.md) | Every closure implements `FnOnce`. A closure that neither moves out of nor mutates its captures can also implement `Fn`, including when the closure acquired those captures through `move`. | [Closure Types](https://doc.rust-lang.org/reference/types/closure.html#call-traits-and-coercions) |
| [09 · Iterators: Lazy, Composable, Zero-Cost](../../../rust-language/09-COLLECTIONS-ITERATORS-AND-RANGES.md) | Constructing a `map` adapter does not call its mapping function. The work happens as a consumer requests items from the iterator. | [Iterator in std::iter](https://doc.rust-lang.org/std/iter/trait.Iterator.html) |
| [10 · Why You Cannot Index a String](../../../rust-language/10-STRINGS-TEXT-AND-UNICODE.md) | A byte range used to slice a `str` must start and end at UTF-8 code point boundaries. Use `get` when the offsets may be invalid and you want an `Option`. | [str](https://doc.rust-lang.org/std/primitive.str.html) |
| [11 · The `?` Operator and `From` Conversion](../../../rust-language/11-ERRORS-RESULT-OPTION-AND-PANIC.md) | On a `Result`, `?` unwraps `Ok`. For `Err`, it returns early and converts the error using `From` when required by the enclosing return type. | [Operator Expressions](https://doc.rust-lang.org/reference/expressions/operator-expr.html#the-try-propagation-expression) |
| [12 · Crate: The Compilation Unit](../../../rust-language/12-MODULES-CRATES-PACKAGES-AND-VISIBILITY.md) | The compiler starts from one crate root source file. That file can include additional module files, which remain part of the same crate. | [Crates and Source Files](https://doc.rust-lang.org/reference/crates-and-source-files.html) |
| [13 · Declarative Macros: `macro_rules!`](../../../rust-language/13-MACROS-ATTRIBUTES-AND-CODE-GENERATION.md) | `macro_rules!` tries its rules in declaration order and transcribes the first successful match. If transcription fails, it does not try subsequent rules. | [Macros by Example](https://doc.rust-lang.org/reference/macros-by-example.html) |
| [14 · The `Future` Trait, Poll, and Wakers](../../../rust-language/14-ASYNC-FUTURES-AND-PINNING.md) | A future returning `Pending` arranges for a wake when it can make progress. If it stores a waker across polls, it should retain the one from the most recent `Context`. | [Future in std::future](https://doc.rust-lang.org/std/future/trait.Future.html) |
| [15 · Scoped Threads and Data Parallelism](../../../rust-language/15-THREADS-SEND-SYNC-LOCKS-AND-ATOMICS.md) | Scoped threads can borrow data from the surrounding environment because the scope joins any remaining scoped threads before it returns. | [scope in std::thread](https://doc.rust-lang.org/std/thread/fn.scope.html) |
| [16 · Interior Mutability: Mutate Through `&T`](../../../rust-language/16-SMART-POINTERS-INTERIOR-MUTABILITY-AND-SELF-REFERENCE.md) | `RefCell` checks borrowing at runtime. A conflicting `borrow_mut` panics, while `try_borrow_mut` reports the conflict as an error. | [RefCell in std::cell](https://doc.rust-lang.org/std/cell/struct.RefCell.html) |
| [17 · The Five Powers (and What `unsafe` Does *Not* Do)](../../../rust-language/17-UNSAFE-RUST-FFI-AND-ABI.md) | An `unsafe fn` defines obligations for its callers. An `unsafe` block asserts that the obligations of the unsafe operations it contains have been satisfied. | [The unsafe Keyword](https://doc.rust-lang.org/reference/unsafe-keyword.html) |
| [18 · `const` vs `static`](../../../rust-language/18-CONST-STATICS-CFG-FEATURES-AND-EDITIONS.md) | A static represents an allocation, and references to that static refer to the same allocation. This matters when shared identity is part of the design. | [Static Items](https://doc.rust-lang.org/reference/items/static-items.html) |
| [19 · Doc Tests: Documentation That Cannot Rot](../../../rust-language/19-TESTING-DOCUMENTATION-FUZZING-AND-BENCHMARKING.md) | A Rust code example marked `no_run` is compile-checked without running it. A `compile_fail` example must fail compilation, although that alone does not establish the reason for failure. | [Documentation Tests](https://doc.rust-lang.org/rustdoc/write-documentation/documentation-tests.html) |
| [20 · Cargo SemVer: What Breaks](../../../rust-language/20-API-DESIGN-SEMVER-AND-ADVANCED-TYPE-PATTERNS.md) | Adding a variant to a public enum can break exhaustive downstream matches. Marking the enum `#[non_exhaustive]` before publishing it requires downstream code to handle future variants. | [SemVer Compatibility](https://doc.rust-lang.org/cargo/reference/semver.html) |

## Sixth rollout module · Rust Architecture

All 21 guides now have sourced drafts. Inline links and bibliography entries
rendered for all 21, bringing local Markdown-renderer coverage to 101 guides.
The module passed 21 literal round trips and 22 MDCROP views. FLETCH found
zero registry findings.
Using Rust 1.95.0 on Windows, `rustc --edition=2024 --crate-type=lib
--emit=mir,metadata,llvm-ir` produced a MIR basic block, separate Rust
metadata, and an LLVM IR definition from a two-argument library function.
The compiler development guide describes current implementation details.
Independent review, reader tasks, and the guide examples remain open.

| Guide and section | Claim checked |
| --- | --- |
| [00 · The Three Boundaries That Organize Everything](../../../rust-architecture/00-OVERVIEW.md) | The compiler is organized around queries that request intermediate results as needed. Some analysis still runs for code that never reaches code generation. |
| [01 · RFCs, Feature Gates, and Stabilization](../../../rust-architecture/01-PROJECT-GOVERNANCE-RFCS-AND-RELEASE-TRAIN.md) | Rust's RFC process records community review of substantial proposed changes. An accepted RFC can guide implementation while the feature's implementation and release status must be checked separately. |
| [02 · Toolchain Names and Selection](../../../rust-architecture/02-RUSTUP-TOOLCHAINS-COMPONENTS-AND-TARGETS.md) | Rustup components are installable parts of a toolchain. Check availability for the toolchain you selected, since some components may be unavailable for a given channel or platform. |
| [03 · Driver and Session](../../../rust-architecture/03-RUSTC-DRIVER-SESSION-AND-QUERY-SYSTEM.md) | The compiler represents much of its work as keyed queries. A query provider computes an answer and may request other queries, making their dependencies available to the compiler. |
| [04 · Two-Stage Lexing and Symbol Interning](../../../rust-architecture/04-LEXING-PARSING-AST-AND-DIAGNOSTIC-SPANS.md) | The compiler separates low-level tokenization in `rustc_lexer` from the higher-level lexer that supplies tokens to the parser. |
| [05 · Hygiene: Spans Carry Expansion History](../../../rust-architecture/05-MACRO-EXPANSION-HYGIENE-AND-NAME-RESOLUTION.md) | The compiler associates expansion information with spans so resolution can distinguish contexts originating in different macro expansions. |
| [06 · Lowering as Controlled Desugaring](../../../rust-architecture/06-HIR-LOWERING-AND-MIDDLE-LEVEL-IDENTITY.md) | HIR is built from the parsed, expanded program. Its lowering removes some syntactic conveniences, such as the source-level `for` loop form. |
| [07 · InferCtxt, Unification, and Fallback](../../../rust-architecture/07-TYPE-INFERENCE-CHECKING-AND-REGION-CONSTRAINTS.md) | Inference uses variables for types that are still unknown. Equality and subtyping constraints gradually narrow what those variables can represent. |
| [08 · Goals and Obligations](../../../rust-architecture/08-TRAIT-SOLVING-COHERENCE-AND-NEXT-SOLVER.md) | The next-generation solver represents a goal as a predicate together with the parameter environment in which it must hold. |
| [09 · What MIR Is](../../../rust-architecture/09-MIR-CONSTRUCTION-TRANSFORMS-AND-INTERPRETATION.md) | A MIR body represents control flow as basic blocks. Each block contains statements and ends in a terminator, such as a branch or a return. |
| [10 · What Borrowck Proves](../../../rust-architecture/10-BORROW-CHECKING-NLL-AND-POLONIUS.md) | Rustc uses MIR for flow-sensitive checks, including borrow checking. The explicit control-flow graph lets the analysis reason about where a reference can be used. |
| [11 · Mono Item Collection](../../../rust-architecture/11-MONOMORPHIZATION-CODEGEN-UNITS-AND-VTABLES.md) | The collector identifies concrete items that need machine code. The compiler partitions the collected items into codegen units. |
| [12 · Boundary: What rustc Hands to a Backend](../../../rust-architecture/12-BACKENDS-LLVM-CRANELIFT-GCC-AND-MACHINE-CODE.md) | In the LLVM path, rustc translates MIR into LLVM IR before LLVM optimizes it and produces machine code. LLVM IR is specific to that backend path. |
| [13 · rmeta: Metadata Is the Rust Dependency Interface](../../../rust-architecture/13-ARTIFACTS-METADATA-LINKING-AND-DEBUG-INFO.md) | Rust metadata lets downstream compilation inspect the information it needs about another crate. A separate `.rmeta` output carries metadata without machine code. |
| [14 · The Red-Green Algorithm](../../../rust-architecture/14-INCREMENTAL-COMPILATION-FINGERPRINTS-AND-CACHES.md) | When a dependency changes, a query can rerun and still be marked green if its output fingerprint matches the prior result. |
| [15 · Diagnostic Anatomy: What Gets Emitted](../../../rust-architecture/15-DIAGNOSTICS-ERROR-CODES-AND-EXPLAINABILITY.md) | A diagnostic can carry a primary span, additional span labels, and suggestions. Those fields let tools present context alongside the message. |
| [16 · `core`: The Freestanding Base](../../../rust-architecture/16-CORE-ALLOC-STD-PANIC-AND-PLATFORM-LAYERS.md) | A `no_std` crate can use heap-backed types from `alloc` on targets with suitable allocator support. `alloc` supplies types such as `Box`, `Vec`, and `String`. |
| [17 · Resolution, Lockfiles, and Workspaces](../../../rust-architecture/17-CARGO-RESOLUTION-WORKSPACES-AND-FINGERPRINTING.md) | Packages in a single workspace share a `Cargo.lock` at the workspace root. |
| [18 · Build Scripts: The Stable Stdout Protocol](../../../rust-architecture/18-CARGO-BUILD-SCRIPTS-PROC-MACROS-AND-NATIVE-TOOLS.md) | Cargo reads directives emitted on a build script's standard output. The order of emitted instructions can affect the order of arguments passed to the linker. |
| [19 · rustdoc and rustfmt: Documents and Syntax](../../../rust-architecture/19-RUSTDOC-RUSTFMT-CLIPPY-RUST-ANALYZER-AND-MIRI.md) | Rustdoc can extract Rust examples from documentation and run them as tests. A `no_run` example is checked by the compiler without executing its body. |
| [20 · Bootstrap Stages: What Is Built By What](../../../rust-architecture/20-BOOTSTRAP-CI-TESTING-PERF-AND-DISTRIBUTION.md) | The prebuilt stage0 compiler and stage0 standard library are used to build the in-tree stage1 compiler. The stage labels describe which compiler built an artifact. |

## Seventh rollout module · Rust Application Blueprints

All 16 guides now have sourced drafts. Inline links and bibliography entries
rendered for all 16, bringing local Markdown-renderer coverage to 117 numbered
guides. The module passed 16 literal round trips and 17 MDCROP views, with
zero FLETCH registry findings. In a temporary edition 2024 workspace,
`cargo metadata --offline --format-version 1` reported two members and the
CLI's dependency on the domain package. The workspace had one root lockfile,
and `cargo build --offline -p cli` produced a binary that returned exit status
7 through `std::process::ExitCode`. Independent review, external reader
checks, and the remaining example executions are open.

| Guide and section | Claim checked |
| --- | --- |
| [00 · A Baseline Workspace Shape](../../../rust-application-blueprints/00-OVERVIEW.md) | Treat the workspace as a build and coordination boundary. It shares a lockfile and normally a target directory, while its member packages can define distinct executables and libraries. |
| [01 · Cross-Cutting Concerns as Explicit Policy](../../../rust-application-blueprints/01-BLUEPRINT-CONTRACT-ANATOMY-AND-CROSS-CUTTING-CONCERNS.md) | Use Cargo features for build-time capabilities that compose additively. Make mutually exclusive operational policies explicit in runtime configuration where the same binary must support several deployments. |
| [02 · Command and Stream Contracts](../../../rust-application-blueprints/02-CLI-AND-DEVELOPER-TOOL.md) | Rust can derive the process exit status from the `Termination` implementation of the return type of `main`. When exit codes are part of the CLI contract, specify how each failure class maps to a status. |
| [03 · Request Lifecycle and Authority](../../../rust-application-blueprints/03-HTTP-AND-API-SERVICE.md) | HTTP calls a method idempotent when repeated identical requests have the same intended effect as one request. The server may still log each request or return different responses. |
| [04 · Delivery Semantics](../../../rust-application-blueprints/04-ASYNC-WORKER-AND-QUEUE-CONSUMER.md) | Kafka consumers that record their offset after processing can process the same record again when a crash occurs between processing and the offset update. If processing writes to another system, coordinate the output and progress record at that boundary. |
| [05 · Time, Window, and Overlap Contracts](../../../rust-application-blueprints/05-SCHEDULED-AND-BATCH-JOB.md) | Use `Instant` for measuring elapsed time within a run. Keep wall-clock timestamps and schedule time zones explicit when identifying which input window a job should process. |
| [06 · Transform, Quality, and Rejection](../../../rust-application-blueprints/06-DATA-PIPELINE-AND-ETL.md) | Arrow defines a columnar representation for in-memory data. It can carry typed batches between pipeline stages, while your pipeline still defines which schema changes and invalid rows it accepts. |
| [07 · Message Semantics and Authority](../../../rust-application-blueprints/07-EVENT-DRIVEN-AND-MESSAGING-APPLICATION.md) | CloudEvents 1.0.2 requires the combination of `source` and `id` to identify a distinct event. Use both fields when applying that identity rule across multiple producers. |
| [08 · Public API and Authority](../../../rust-application-blueprints/08-REUSABLE-LIBRARY-AND-SDK.md) | Review changes to public types as compatibility changes. For example, adding a field to a public struct can break callers that construct it with a struct literal. |
| [09 · Capability and Lifecycle Contract](../../../rust-application-blueprints/09-PLUGIN-AND-EXTENSION-HOST.md) | A WebAssembly component world declares the interfaces or functions the component imports and exports. Use that declaration to review what the host provides to a plugin and what the host can call. |
| [10 · Select the Execution Contract](../../../rust-application-blueprints/10-WEBASSEMBLY-AND-COMPONENT-APPLICATION.md) | Rust's `wasm32-wasip2` target produces a WebAssembly component for WASI Preview 2. Choose a host that can instantiate components and supply the imports the application needs. |
| [11 · Memory, Time, Power, and Faults](../../../rust-application-blueprints/11-EMBEDDED-AND-EDGE-DEVICE.md) | A bare-metal `no_std` build uses `core` without linking `std`. If the application uses heap allocation, establish how the target supplies an allocator and where its memory comes from. |
| [12 · Service Lifecycle](../../../rust-application-blueprints/12-WINDOWS-SERVICE-AND-DESKTOP-NATIVE-INTEGRATION.md) | A Windows service registers its control handler with the Service Control Manager and reports service status during initialization. Keep those lifecycle responsibilities in the service adapter. |
| [13 · Failure, Consistency, and Coordination](../../../rust-application-blueprints/13-MULTI-SERVICE-DISTRIBUTED-APPLICATION.md) | Retries at several layers can multiply requests to an overloaded dependency. Assign responsibility for retries at a specific boundary and check it against the request's end-to-end deadline. |
| [14 · One-Workspace Layout](../../../rust-application-blueprints/14-MONOREPO-AND-MULTI-WORKSPACE-APPLICATION.md) | A workspace shares its root `Cargo.lock` and, by default, its target directory. That gives the collection of packages a common resolution and build location even when packages are released separately. |
| [15 · Evolution Paths](../../../rust-application-blueprints/15-BLUEPRINT-SELECTION-AND-EVOLUTION.md) | Use `cargo metadata --format-version 1` to inspect workspace members and the resolved dependency graph before and after splitting a package. The explicit format version makes the JSON contract clear to consumers. |

## Eighth rollout module · Rust Performance

All 16 guides now render inline citations and bibliography entries, bringing
local Markdown-renderer coverage to 133 numbered guides. The module passed
16 literal round trips, 17 MDCROP views, and FLETCH registry validation with
zero findings. On Windows with Cargo and Rust 1.95.0, an offline release build
with `cargo build --offline --release --timings` emitted a build timing HTML
report. The resulting binary confirmed that `Vec::clear` retains capacity
and that `write_all` completes a buffer through a writer that accepts at most
two bytes per call. Independent review, external reader tasks, and the other
example executions remain open.

| Guide and section | Claim checked |
| --- | --- |
| [00 · Four Questions Before Any Optimization](../../../rust-performance/00-OVERVIEW.md) | A microbenchmark can isolate the cost of one operation. Use a representative end-to-end workload to check whether that cost matters to the result you are optimizing. |
| [01 · Baselines and Experimental Design](../../../rust-performance/01-MEASUREMENT-METHODOLOGY-WORKLOADS-BASELINES-AND-VARIANCE.md) | Measure the baseline and candidate under comparable conditions. Repeat the runs and look at their variation before attributing a difference to the code change. |
| [02 · Dev and Release Are Policy Bundles](../../../rust-performance/02-CARGO-PROFILES-RUSTC-OPTIONS-DEBUG-AND-RELEASE-BEHAVIOR.md) | Cargo's built-in release profile enables optimization and disables overflow checks by default. Override the relevant setting explicitly when the shipped binary needs different behavior. |
| [03 · Sampling, Instrumentation, and Tracing](../../../rust-performance/03-CPU-PROFILING-AND-FLAME-GRAPHS.md) | In a standard CPU flame graph, a frame's width represents its share of sampled stacks. The horizontal order groups stacks by name and does not show when the calls occurred. |
| [04 · Collection Capacity and Reuse](../../../rust-performance/04-ALLOCATION-OWNERSHIP-MEMORY-FOOTPRINT-AND-ALLOCATORS.md) | `Vec::clear` drops the elements and preserves the allocated capacity for reuse. A drop in logical length therefore does not imply a matching drop in allocated capacity. |
| [05 · Layout Contracts](../../../rust-performance/05-DATA-LAYOUT-CACHE-LOCALITY-SIMD-AND-VECTORIZATION.md) | The default Rust representation permits fields to be reordered. Use an explicit representation when layout is part of an external interface, and check each field type against that interface's layout contract. |
| [06 · Bounds Checks](../../../rust-performance/06-ITERATORS-GENERICS-DISPATCH-INLINING-AND-CODEGEN.md) | Iteration over a slice avoids indexing it manually. If indexing is needed, bounds checks may be eliminated when the compiler can prove the index is valid. Check the emitted code before counting on that optimization. |
| [07 · Polling and Cooperative Scheduling](../../../rust-performance/07-ASYNC-RUNTIME-SCHEDULING-TASKS-AND-LATENCY.md) | Tokio's fairness guarantee assumes a bounded number of tasks and a bounded time for each poll to return. Long work within a single poll can invalidate that assumption. |
| [08 · Locks: Cost Is Mostly Contention](../../../rust-performance/08-THREADS-SYNCHRONIZATION-ATOMICS-AND-CONTENTION.md) | A relaxed atomic operation gives atomicity for that access but does not order other memory accesses. The choice of ordering must follow the synchronization contract before it is tuned for speed. |
| [09 · Correct Read/Write Loops](../../../rust-performance/09-FILES-NETWORKING-BUFFERING-AND-IO.md) | `Write::write` may report that it consumed only a prefix. `write_all` keeps writing until the whole buffer is accepted or an error occurs. |
| [10 · Borrowed vs Owned Parsing](../../../rust-performance/10-PARSING-SERIALIZATION-COMPRESSION-AND-DATA-MOVEMENT.md) | A deserializer that can lend input data may return a value borrowing from that input. When the parsed value must outlive the input buffer, request an owned result. |
| [11 · PGO: Optimize for an Observed Workload](../../../rust-performance/11-LINKING-LTO-PGO-BOLT-AND-BINARY-SIZE.md) | Rustc's PGO workflow first builds an instrumented binary, collects profile data from representative runs, and then rebuilds using the profile. Keep a separate workload to check how well the gains generalize. |
| [12 · Cargo Timings](../../../rust-performance/12-COMPILE-TIME-PERFORMANCE-WORKSPACES-INCREMENTAL-BUILDS-AND-CI-CACHES.md) | `cargo build --timings` generates an HTML report with compilation unit durations and concurrency. Use it to find units worth investigating before opening a compiler pass profile. |
| [13 · Protect the Benchmark from the Optimizer](../../../rust-performance/13-BENCHMARKING-STATISTICS-CRITERION-AND-REGRESSION-GATES.md) | Use `std::hint::black_box` to discourage optimizations such as folding known benchmark inputs. Its effect is best effort and may vary by platform and compiler backend. |
| [14 · Instrumentation Without Cardinality Collapse](../../../rust-performance/14-PRODUCTION-PROFILING-TELEMETRY-CAPACITY-AND-COST.md) | The OpenTelemetry metrics SDK specifies cardinality limits and an overflow aggregation for measurements that would create excess attribute combinations. Keep dimensions bounded and check how overflow affects the view you use for diagnosis. |
| [15 · Evidence Packet](../../../rust-performance/15-OPTIMIZATION-DECISION-MAP-AND-RELEASE-GATE.md) | Record the exact workload and metric used in the before-and-after measurement. Make the decision on the performance measure the release is intended to improve. |

## Ninth rollout module · Rust Production Engineering

All 16 guides render inline citation links and bibliography entries.
All 16 PROOF round trips and 17 MDCROP views passed. FLETCH reported zero
findings, and the source exports retained every citation key.
With Rust and Cargo 1.95.0 on Windows, the journal example from guide 12
passed both tests under `cargo test --offline --locked`. Recovery discarded
the pending update and preserved the committed update. The example uses an
in-memory journal. The example from guide 14 compiled with
`rustc --edition=2024` and printed 99.9200% attainment and 200 remaining
budgeted failures out of 1,000 allowed. Independent review, external reader
checks, and the other example executions remain open.

The full local build verified generated citations for 149 of 2,485 numbered
guide routes, up 123 from the baseline. The home page linked to the guide
directory, whose 242 module pages together linked all 2,485 guides. The same
routes appeared in the MkDocs search index. No guide routes were added or
retired, and no baseline route lost its citations. The revised source queue
contains 2,336 uncited routes, with candidate reference sections in 48.

| Guide and section | Claim checked |
| --- | --- |
| [00 · The Operating Loop](../../../rust-production-engineering/00-OVERVIEW.md) | Assign an incident commander and define responsibilities for operations and communication before an incident. The same process can scale down for a small team. |
| [01 · Classify Before Choosing a Mechanism](../../../rust-production-engineering/01-CONFIGURATION-ENVIRONMENTS-AND-SECRETS.md) | A Kubernetes Secret is a separate resource for sensitive data. Kubernetes documents that Secrets are stored unencrypted in etcd by default, so check cluster encryption and access separately. |
| [02 · Context Propagation](../../../rust-production-engineering/02-STRUCTURED-LOGGING-AND-TRACING.md) | W3C Trace Context specifies the HTTP headers `traceparent` and `tracestate` for passing trace context among services. Keep the propagation contract consistent across boundaries. |
| [03 · Metric Types and Semantics](../../../rust-production-engineering/03-METRICS-HEALTH-AND-TELEMETRY-DESIGN.md) | Prometheus counters increase or reset. Use a gauge for a quantity such as current queue depth, which can rise and fall. |
| [04 · Panic Policy](../../../rust-production-engineering/04-ERRORS-PANICS-CRASHES-AND-DIAGNOSTICS.md) | `catch_unwind` can catch unwinding panics. A build configured to abort on panic exits instead, so a catch boundary cannot serve as a portable recovery guarantee. |
| [05 · Shutdown Phases](../../../rust-production-engineering/05-PROCESS-LIFECYCLE-SIGNALS-AND-GRACEFUL-SHUTDOWN.md) | Kubernetes allows a grace period for Pod termination and forcibly kills containers that are still running when it expires. Give draining and cleanup a smaller deadline than the enclosing grace period. |
| [06 · Capacity Model](../../../rust-production-engineering/06-ASYNC-RUNTIME-CONCURRENCY-AND-CAPACITY.md) | Tokio's bounded `mpsc` channel applies backpressure by making asynchronous sends wait when there is no capacity. That bound covers queued items. Cap active work separately if receivers spawn tasks. |
| [07 · Retry Preconditions](../../../rust-production-engineering/07-TIMEOUTS-RETRIES-BACKPRESSURE-AND-RESILIENCE.md) | A timeout leaves the result of a side-effecting operation uncertain. Retry only when its contract makes repetition safe, for example through an idempotency token honored by the server. |
| [08 · Transactions and Isolation](../../../rust-production-engineering/08-PERSISTENCE-TRANSACTIONS-AND-DATA-ACCESS.md) | SQLite permits only one writer at a time. In WAL mode a read transaction sees a snapshot, even if a concurrent writer commits changes. |
| [09 · Artifact Set](../../../rust-production-engineering/09-PACKAGING-ARTIFACTS-RELEASES-AND-UPGRADES.md) | `cargo build --locked` fails if Cargo needs to create or update the lockfile. Record the compiler, target, profile, and inputs separately to identify the artifact you produced. |
| [10 · Kubernetes Is a Control-Plane Choice](../../../rust-production-engineering/10-CONTAINERS-KUBERNETES-SYSTEMD-AND-WINDOWS-SERVICES.md) | Kubernetes treats Pods as disposable. A controller can create a replacement after failure, but that replacement has a new identity. Keep durable state outside the individual Pod lifecycle. |
| [11 · Integration Gates](../../../rust-production-engineering/11-CI-CD-AND-PROMOTION.md) | `cargo test` can run unit, integration, and documentation tests. Record any flags that restrict the selected packages or targets so the gate describes what actually ran. |
| [12 · Fault Model](../../../rust-production-engineering/12-TESTING-STAGING-FAULT-INJECTION-AND-RECOVERY.md) | Include failure and recovery scenarios alongside ordinary behavior. Define the expected observable result before injecting a fault so the exercise can distinguish detection from successful recovery. |
| [13 · First Questions](../../../rust-production-engineering/13-PRODUCTION-DEBUGGING-AND-INCIDENT-RESPONSE.md) | Establish who coordinates the incident and who makes operational changes. A shared incident document keeps status and decisions visible while responders investigate. |
| [14 · Burn-Rate Alerts](../../../rust-production-engineering/14-SLOS-RUNBOOKS-OWNERSHIP-AND-COST.md) | Burn rate measures error budget consumption relative to the rate that would exhaust the budget over the SLO window. Use both short and long windows to detect sustained excessive burn while dropping alerts promptly after recovery. |
| [15 · Mandatory Evidence Set](../../../rust-production-engineering/15-OPERATIONAL-READINESS-AND-RELEASE-GATES.md) | Run the build with the same target and profile used for the release. `--locked` checks dependency resolution against the lockfile, while the release record identifies which artifact passed the gates. |

## Tenth rollout module · Rust Crate Ecosystem

All 16 guides render inline citations and bibliography entries, bringing
local Markdown-renderer coverage to 165 numbered guides. The full-site
checkpoint before this module measured 149. The module passed 16 literal round
trips, 17 MDCROP views, and FLETCH validation with zero findings.

A local three-package Cargo 1.95.0 workspace verified that `1.2.3` accepted
1.2.4 and `=1.2.3` rejected it. One dependency edge enabled the defaults
that the other edge disabled, as reported by `cargo metadata` and
`cargo tree -e features`. `cargo metadata --frozen` failed without the shared
lockfile and succeeded after offline lockfile generation. Independent review,
external reader checks, and the other example executions remain open.

| Guide and section | Claim checked |
| --- | --- |
| [00 · Four Systems, Not One](../../../rust-crate-ecosystem/00-OVERVIEW.md) | Cargo's metadata output identifies workspace packages and resolved dependencies. Use it to inspect the graph your project actually resolves. |
| [01 · Discovery Funnel](../../../rust-crate-ecosystem/01-CRATE-TAXONOMY-DISCOVERY-AND-ALTERNATIVES.md) | `cargo info` can show the available package metadata and features for a particular version. Record the version you evaluated so the comparison can be repeated. |
| [02 · Evidence Ledger](../../../rust-crate-ecosystem/02-EVALUATION-SCORECARDS-AND-EVIDENCE.md) | Use `cargo tree -e features` to inspect why features are enabled. Record the target and feature options with that output so the evidence can be reproduced. |
| [03 · Cargo Version Requirements](../../../rust-crate-ecosystem/03-SEMVER-MSRV-DEPENDENCY-CONSTRAINTS-AND-COMPATIBILITY.md) | A plain Cargo version such as `1.2.3` uses a caret requirement. To request only that version, use `=1.2.3`. |
| [04 · Feature Unification](../../../rust-crate-ecosystem/04-CARGO-FEATURES-UNIFICATION-AND-OPTIONAL-DEPENDENCIES.md) | A dependency can receive features from more than one edge in the graph. Disabling its defaults on one edge still allows another edge to enable them. |
| [05 · Workspace Mechanics](../../../rust-crate-ecosystem/05-WORKSPACE-ARCHITECTURE-AND-DEPENDENCY-DIRECTION.md) | The workspace root can declare common dependencies under `workspace.dependencies`. Each member opts in by setting `workspace = true` on its dependency entry. |
| [06 · Locked, Offline, and Frozen](../../../rust-crate-ecosystem/06-LOCKFILES-REPRODUCIBILITY-AND-UPDATE-POLICY.md) | `--locked` requires Cargo to preserve the lockfile. `--offline` prevents network access. `--frozen` applies both restrictions. |
| [07 · Source Replacement](../../../rust-crate-ecosystem/07-CRATES-IO-ALTERNATE-REGISTRIES-SOURCE-REPLACEMENT-AND-VENDORING.md) | Cargo expects a replacement source to provide the same package contents as the original source. Use a patch when the point is to substitute a modified package. |
| [08 · `cargo-audit`: Known Advisory Matching](../../../rust-crate-ecosystem/08-CARGO-AUDIT-CARGO-DENY-CARGO-VET-ADVISORIES-AND-SUPPLY-CHAIN-CONTROLS.md) | `cargo-audit` checks the project's lockfile against the RustSec Advisory Database. Record the database update date when retaining the result as review evidence. |
| [09 · Manifest License Fields](../../../rust-crate-ecosystem/09-LICENSING-PROVENANCE-AND-ATTRIBUTION.md) | Cargo uses `license` for an SPDX license expression and `license-file` to name a file containing license terms. Keep the published package metadata and referenced files together in review. |
| [10 · Stewardship Review](../../../rust-crate-ecosystem/10-MAINTENANCE-STEWARDSHIP-BUS-FACTOR-AND-FORKS.md) | Cargo distinguishes individual owners and team owners. Individual owners can manage ownership, so a team listed as an owner does not by itself establish that someone can add a successor. |
| [11 · Target-Specific Dependencies](../../../rust-crate-ecosystem/11-TARGET-PLATFORM-COMPATIBILITY-AND-NO-STD.md) | Cargo supports dependency tables keyed by a target triple or a target condition such as `cfg(windows)`. Test the package on each supported target because the dependency graph can change with that choice. |
| [12 · `build.rs` as Executed Code](../../../rust-crate-ecosystem/12-NATIVE-DEPENDENCIES-BUILD-SCRIPTS-AND-SYSTEM-PACKAGES.md) | Cargo compiles and runs a build script before building its package. Cross-compiling code in the script should consult target environment variables because `cfg!` in the script describes the host build. |
| [13 · Procedural Macros](../../../rust-crate-ecosystem/13-PROC-MACROS-CODE-GENERATION-AND-TOOL-DEPENDENCIES.md) | Procedural macros run during compilation and can access resources available to the compiler, including the filesystem. Include them when reviewing build-time dependencies. |
| [14 · Path Plus Version for Publishable Workspaces](../../../rust-crate-ecosystem/14-INTERNAL-CRATES-API-BOUNDARIES-PUBLISHING-AND-DEPRECATION.md) | A dependency can specify `path` and `version` together. Cargo uses the path locally and checks its version, while the published package relies on the registry version requirement. |
| [15 · Supported Profile Record](../../../rust-crate-ecosystem/15-SUPPORTED-PROFILES-RENEWAL-AND-REMOVAL.md) | The manifest's `rust-version` declares the supported minimum toolchain. For a supported profile, record the tested compiler alongside the target and enabled features. |

## Eleventh rollout module · Rust Interop and Migration

All 16 guides render inline citations and bibliography entries, bringing local
Markdown-renderer coverage to 181 numbered guides. The module passed 16 literal
round trips, 17 MDCROP views, and FLETCH validation with zero findings.
On Windows using Rust 1.95.0, `rustc --edition=2024` compiled the child-process
example from guide 11 and a small fixture worker. The parent accepted a valid
newline-framed reply and rejected both an oversized reply and a reply missing
its newline. Independent review, external reader checks, and the other example
executions remain open.

| Guide and section | Claim checked |
| --- | --- |
| [00 · The Boundary Ladder](../../../rust-interop-migration/00-OVERVIEW.md) | For a WebAssembly component, WIT declares the imports and exports at the boundary. Treat the host's ability to provide those imports as a compatibility requirement. |
| [01 · Inventory the Estate, Not Just the Repository](../../../rust-interop-migration/01-ESTATE-DISCOVERY-MIGRATION-ECONOMICS-AND-BOUNDARY-SELECTION.md) | Identify which user-facing paths can move independently. A phased replacement needs a way to route migrated behavior to the new implementation while the remaining behavior stays available. |
| [02 · C ABI: The Native Lingua Franca](../../../rust-interop-migration/02-C-ABI-WIRE-PROTOCOLS-WIT-COMPONENTS-AND-PROCESS-BOUNDARIES.md) | A C calling convention and the layout of the data it carries are distinct contracts. Review the representation of each field that crosses the boundary, including nested types. |
| [03 · Implement an Opaque Handle](../../../rust-interop-migration/03-C-INTEROP.md) | Keep the fields of an opaque type private to the implementation. Give C callers a pointer and documented operations on that pointer, including how and when to release it. |
| [04 · A `cxx` Bridge](../../../rust-interop-migration/04-CPP-INTEROP.md) | CXX generates both sides of shared structs from declarations in its bridge module. The permitted field types still follow CXX's supported type mappings. |
| [05 · Own Native Resources with `SafeHandle`](../../../rust-interop-migration/05-DOTNET-CSHARP-INTEROP.md) | Microsoft recommends `SafeHandle` for owning unmanaged handles. Pair each native acquisition with the native release operation and keep the resource alive for calls that use it. |
| [06 · GIL, Threads, and Reentrancy](../../../rust-interop-migration/06-PYTHON-INTEROP.md) | PyO3 can detach a thread from the Python interpreter for Rust-only work. Keep Python object access within the attached portion, including when a callback returns to Python. |
| [07 · Node-API versus WebAssembly](../../../rust-interop-migration/07-NODEJS-JAVASCRIPT-INTEROP.md) | Node-API gives addons ABI stability when they restrict themselves to its supported ABI surface. The guarantees do not automatically extend to separate native libraries that an addon links. |
| [08 · FFM Shape](../../../rust-interop-migration/08-JVM-INTEROP.md) | In Java 22, an arena governs the lifetime of memory segments allocated through it. A confined arena also restricts their use to the owning thread. |
| [09 · Apartments, Marshaling, and Callbacks](../../../rust-interop-migration/09-COM-WINRT-AND-WINDOWS-NATIVE-BOUNDARIES.md) | A single-threaded COM apartment has one thread, and COM marshals calls between apartments as required. Treat the apartment as part of the contract before passing an interface to another thread. |
| [10 · Expand, Migrate, Contract](../../../rust-interop-migration/10-DATABASES-FILES-SCHEMAS-AND-DATA-FORMATS.md) | Add the new form while keeping the old form usable, migrate its consumers, and remove the old form after migration. Apply those phases separately when old consumers and new writers may overlap. |
| [11 · Child Process Example](../../../rust-interop-migration/11-PROCESSES-SERVICES-IPC-AND-NETWORKING.md) | Dropping a Rust `Child` handle does not wait for the process. The parent should define how it waits for or reaps the child during normal completion and shutdown. |
| [12 · Four Ownership Patterns](../../../rust-interop-migration/12-OWNERSHIP-ALLOCATION-ERRORS-AND-UNWINDING-ACROSS-BOUNDARIES.md) | When a native object has a library-specific allocation and release pair, preserve that pair across language bindings. Expose the release operation alongside the acquisition API so each caller knows which side owns cleanup. |
| [13 · Callback ABI](../../../rust-interop-migration/13-ASYNC-THREADING-CALLBACKS-AND-CANCELLATION.md) | When a foreign library invokes callbacks asynchronously, coordinate deregistration with the lifetime of the Rust object used by the callback. Release that object only after the foreign side guarantees callbacks have stopped. |
| [14 · Artifact Types](../../../rust-interop-migration/14-PACKAGING-DEPLOYMENT-VERSIONING-AND-SUPPORT.md) | Rust's `cdylib` output is intended for loading from a foreign language, while `rlib` is a Rust library artifact used by the Rust compiler. |
| [15 · Phase Gates](../../../rust-interop-migration/15-STRANGLER-ROLLOUT-ROLLBACK-AND-EXIT.md) | Use staged routing to move one part of the system at a time. Define which traffic is eligible and keep the old route available until the new path meets the exit criteria. |

## Twelfth rollout module · Rust Security Assurance

All 16 guides render inline citations and bibliography entries, bringing local
Markdown-renderer coverage to 197 numbered guides. The module passed 16 literal
round trips, 17 MDCROP views, and FLETCH validation with zero findings.
On Windows, the guide's `Get-FileHash` SHA-256 command agreed with an independent
hash of a Rust 1.95.0 release artifact. A changed rebuild at the same package
version had a different digest. This exercise verifies artifact identification.
Independent review, external reader checks, and other example executions
remain open.

| Guide and section | Claim checked |
| --- | --- |
| [00 · Assurance Is a Chain of Scoped Claims](../../../rust-security-assurance/00-OVERVIEW.md) | NIST's Secure Software Development Framework organizes practices around preparing the organization, protecting software, producing well-secured software, and responding to vulnerabilities. Use evidence from each area when assessing a release. |
| [01 · 3. Draw Trust Boundaries, Including Build Time](../../../rust-security-assurance/01-THREAT-MODELS-ASSETS-AND-TRUST-BOUNDARIES.md) | A threat model records how the system is structured and identifies where threats arise. Mark crossings on the data flow and state what authority changes at each crossing. |
| [02 · Unsafe Is a Universal Obligation](../../../rust-security-assurance/02-SAFE-RUST-UNSAFE-OBLIGATIONS-AND-ASSURANCE-OWNERSHIP.md) | An `unsafe fn` may impose conditions that its caller must meet. A safe wrapper must establish those conditions for all inputs its safe API accepts. |
| [03 · Validity Is Type-Specific](../../../rust-security-assurance/03-RUST-MEMORY-MODEL-UNDEFINED-BEHAVIOR-AND-VALIDITY.md) | The Rust Reference gives validity requirements for individual types. For example, a `bool` must have a valid Boolean representation, and references must satisfy alignment and validity requirements. |
| [04 · Inspect Resolution, Features, and Targets](../../../rust-security-assurance/04-DEPENDENCY-AND-REGISTRY-SUPPLY-CHAIN-SECURITY.md) | `cargo tree -e features` can show why Cargo enabled a feature. Capture the target and command options with the graph to make dependency review reproducible. |
| [05 · Host Code: Build Scripts and Proc Macros](../../../rust-security-assurance/05-BUILD-SCRIPTS-PROC-MACROS-COMPILERS-AND-BUILD-TRUST.md) | Procedural macros run during compilation with access to resources available to the compiler. Review newly introduced procedural macros alongside other code your build executes. |
| [06 · Randomness: Distinguish Simulation from Security](../../../rust-security-assurance/06-SECRETS-CRYPTOGRAPHY-RANDOMNESS-AND-KEY-HANDLING.md) | `getrandom` obtains random bytes from system sources. If the source fails, propagate the error for operations requiring secure randomness instead of substituting a predictable seed. |
| [07 · Serde-Specific Review](../../../rust-security-assurance/07-PARSING-DESERIALIZATION-INPUT-VALIDATION-AND-PROTOCOL-ABUSE.md) | Serde documents that self-describing formats such as JSON ordinarily ignore unknown fields. Use `deny_unknown_fields` for closed schemas and make the compatibility choice explicit. |
| [08 · Bounded Concurrency](../../../rust-security-assurance/08-CONCURRENCY-RESOURCE-EXHAUSTION-AND-DENIAL-OF-SERVICE.md) | A bounded Tokio channel applies backpressure when its queue fills. Limit concurrently running work separately when consumers can move queued items into independent tasks. |
| [09 · Specify the ABI Contract](../../../rust-security-assurance/09-FFI-NATIVE-LIBRARIES-KERNELS-AND-SANDBOX-BOUNDARIES.md) | Document ownership, destruction, and unwinding rules alongside the native types and calling convention. For calls that may unwind across the boundary, choose the ABI according to the language contract. |
| [10 · Choose the Right Test Generator](../../../rust-security-assurance/10-FUZZING-PROPERTY-TESTING-AND-CORPUS-MANAGEMENT.md) | Property tests generate inputs from a defined strategy and shrink failures to simpler cases. Choose a strategy that represents the inputs your API contract accepts, and record the properties it checks. |
| [11 · Miri: Dynamic Rust Semantics](../../../rust-security-assurance/11-MIRI-SANITIZERS-LOOM-MODEL-CHECKING-AND-TARGETED-FORMAL-METHODS.md) | Miri interprets Rust MIR and can detect classes of undefined behavior during execution. A successful run speaks to the explored executions and tool configuration. |
| [12 · Distinguish the Evidence Types](../../../rust-security-assurance/12-ARTIFACT-PROVENANCE-SBOMS-SIGNING-AND-REPRODUCIBLE-EVIDENCE.md) | SLSA build provenance describes how an artifact was produced and identifies it in the statement's subject. Verify that subject against the artifact being reviewed before relying on its build details. |
| [13 · Map to the Real Cargo Graph](../../../rust-security-assurance/13-ADVISORIES-VULNERABILITY-RESPONSE-PATCHING-AND-DISCLOSURE.md) | Compare the affected package and version range in the advisory with the versions that actually resolve for the shipped target. Record the advisory identifier with that comparison. |
| [14 · Map Rust Evidence to Control Intent](../../../rust-security-assurance/14-COMPLIANCE-MAPPINGS-SAFETY-CASES-AND-AUDIT-EVIDENCE.md) | Map each control claim to a specific practice and name the artifact or activity that supports it. Keep residual findings open when the collected evidence only covers part of the practice. |
| [15 · 1. Freeze the Decision Scope](../../../rust-security-assurance/15-SECURITY-RELEASE-GATE-AND-ASSURANCE-CASE.md) | Identify the artifact by digest and tie build provenance to that identity. That preserves the scope of the release decision when a later build has the same version label. |

## Thirteenth rollout module · Probability and Statistics

Nine new guide drafts join the limit-theorems pilot. All ten guides render
inline citations and bibliography entries, bringing local Markdown-renderer
coverage to 206 numbered guides. The module passed ten literal round trips,
eleven MDCROP views, and FLETCH validation with zero findings.

Python 3.12 exact-rational sanity checks verified that a Beta(2, 3) prior
and seven successes in ten trials give a Beta(9, 6) posterior kernel. A
three-point full-rank least-squares fit gave residuals orthogonal to the
constant and predictor columns. Independent review, external reader tasks,
and the remaining guide examples are open.

| Guide | Claim checked |
| --- | --- |
| [Overview](../../../probability-statistics/00-OVERVIEW.md) | Corrected the characterization of probability before Kolmogorov's axiomatization. |
| [Probability Foundations](../../../probability-statistics/01-PROBABILITY-FOUNDATIONS.md) | Scoped countable additivity to pairwise disjoint events in a sigma-algebra. |
| [Random Variables](../../../probability-statistics/02-RANDOM-VARIABLES.md) | Distinguished the general CDF from mass functions and Lebesgue densities. |
| [Stochastic Processes](../../../probability-statistics/04-STOCHASTIC-PROCESSES.md) | Stated Poisson independence in terms of disjoint intervals and scoped exponential interarrival times to the homogeneous process. |
| [Statistical Inference](../../../probability-statistics/05-STATISTICAL-INFERENCE.md) | Scoped the Fisher information identities and Cramér–Rao bound to regular models and the stated IID sample. |
| [Bayesian Statistics](../../../probability-statistics/06-BAYESIAN-STATISTICS.md) | Tied conjugacy to a particular likelihood and checked the beta-binomial update. |
| [Regression Models](../../../probability-statistics/07-REGRESSION-MODELS.md) | Distinguished the rank condition for unique OLS coefficients from the Gaussian assumptions for the stated likelihood. |
| [Time Series](../../../probability-statistics/08-TIME-SERIES.md) | Defined strict stationarity using all finite index collections and weak stationarity through finite second moments. |
| [Information Geometry](../../../probability-statistics/09-INFORMATION-GEOMETRY.md) | Scoped the Fisher metric connection to the local quadratic term of KL divergence. |

## Fourteenth rollout module · Art History

Eleven new sourced guides join the overview pilot. All twelve render inline
citations and bibliography entries, bringing local Markdown-renderer
coverage to 217 numbered guides. Twelve literal round trips and thirteen
MDCROP views passed, with zero FLETCH findings. The link from the Chinese painting
section to the Tang reading path resolves to its intended section. The
Art Market guide now ties its 2023 sales estimates and geographic shares to
the 2024 Art Basel and UBS report. Independent review and external reader
tasks remain open.

| Guide and section | Claim checked |
| --- | --- |
| [01 · Ancient Egypt](../../../art-history/01-PREHISTORIC-ANCIENT.md) | The Met catalogs a faience wedjat eye as an amulet from a bracelet and dates it to the New Kingdom. The record identifies a specific object, medium, and period for comparison with other examples. |
| [02 · Byzantine Art](../../../art-history/02-BYZANTINE-MEDIEVAL.md) | Burial and commemoration offer a route into medieval Byzantine art. The Met's essay brings together funerary objects and practices, allowing comparison with the church interiors discussed elsewhere in this guide. |
| [03 · Linear Perspective: The Technical Breakthrough](../../../art-history/03-RENAISSANCE.md) | In Masaccio's *Trinity*, painted architecture creates the impression of recession behind the wall. Trace the receding edges to see how the vanishing point organizes the fictive space. |
| [04 · Caravaggio (1571–1610): Tenebrism and the Counter-Reformation](../../../art-history/04-BAROQUE-ROCOCO.md) | The National Gallery dates its *Supper at Emmaus* to 1601. The apostles' outstretched gestures and the basket near the edge of the table bring the moment of recognition toward the viewer. |
| [05 · Neoclassicism](../../../art-history/05-NEOCLASSICISM-ROMANTICISM.md) | Eighteenth-century studies of ancient art and archaeological discoveries helped shape Neoclassicism. Compare which features of a work borrow from an ancient model with how the artist uses them in a contemporary setting. |
| [06 · Technical Innovations of Impressionism](../../../art-history/06-IMPRESSIONISM-POST.md) | The independent Paris exhibition of 1874 helps explain the name Impressionism. The works in the exhibition reflected varied approaches, even where artists shared interests in modern life or the effects of light. |
| [07 · Cubism (1908–1921): The Central Revolution](../../../art-history/07-EARLY-MODERNISM.md) | Collage expanded the materials Cubist artists could use. In the Met's account, Braque and Picasso incorporated paper into work associated with Synthetic Cubism, bringing everyday printed or patterned material into the composition. |
| [08 · Mondrian (1872–1944) and Neo-Plasticism](../../../art-history/08-ABSTRACTION.md) | MoMA dates *Broadway Boogie Woogie* to 1942–43. Compare its small blocks of color along the grid with the continuous dark lines of Mondrian's earlier compositions. |
| [09 · Pop Art (1956–1970)](../../../art-history/09-POSTWAR-CONTEMPORARY.md) | Warhol's *Campbell's Soup Cans* comprises 32 canvases, one for each soup variety represented in the series. The repeated format makes the changing labels legible as differences within a familiar commercial image. |
| [10 · Chinese Literati Painting (Wenrenhua)](../../../art-history/10-NON-WESTERN.md) | Connected the Met’s Tang horse painting record to the reading path on later viewers and marks. |
| [11 · Auction Houses: How the Market Works](../../../art-history/11-ART-MARKET.md) | A sale catalog can document an offered lot without resolving the full history of ownership. Record the dated event and identify any gaps before using a provenance claim to assess the work. |

## Fifteenth rollout module · History of Science

Eight sourced drafts join the overview and Scientific Revolution pilot guides.
All ten render inline citations and bibliography entries, bringing local
Markdown-renderer coverage to 225 numbered guides. Ten literal round trips and
eleven MDCROP views passed, with zero FLETCH findings. The section evidence
below checks publication, manuscript, presentation, and institutional dates
against the appropriate records.

The full local site rendered inline citations on 225 of 2,485 numbered
guides, 199 more than the baseline. All 2,485 appeared in the MkDocs search
index, with no route additions, retirements, or lost baseline citations.
The 2,260 guides still awaiting generated citations had no sections matching
the audit's bibliography heading patterns. Source discovery should now use
the guide's claims and existing inline links, including material outside
recognized bibliography sections.

Reader task for CERN and Darwin–Wallace: distinguish the dates of a
convention's signature and entry into force, then distinguish a society
presentation from a later book publication. Independent review, external
reader tasks, and the remaining claims and examples are open.

| Guide and section | Claim checked |
| --- | --- |
| [01 · Layer 1: Babylonian Astronomy](../../../history-of-science/01-ANCIENT-NATURAL-PHILOSOPHY.md) | One surviving example is the Babylonian astronomical diary cataloged as LBAT 1447. The Cuneiform Digital Library Initiative identifies it as an eclipse report containing a lunar eclipse entry for January 67 BCE. |
| [02 · Layer 2: al-Khwarizmi — Algebra and the Algorithmic Tradition](../../../history-of-science/02-ISLAMIC-GOLDEN-AGE.md) | The Library of Congress provides a copy of al-Khwarizmi's treatise on calculation by completion and balancing. Distinguish the early medieval composition from the later witness that preserves it. |
| [04 · Layer 3: Lavoisier — The Program of Quantitative Chemistry](../../../history-of-science/04-CHEMISTRY-REVOLUTION.md) | Lavoisier's *Traité élémentaire de chimie*, published in Paris in 1789, is a primary source for his presentation of chemical nomenclature and experimental practice. |
| [05 · Layer 2: Electromagnetism — Fields and the Unification of Light](../../../history-of-science/05-PHYSICS-19TH-CENTURY.md) | Maxwell's 1865 paper connected electromagnetic theory with light by comparing the calculated propagation speed of electromagnetic disturbances with measured values for light. The equations in modern vector form are a later presentation. |
| [06 · Layer 1: Einstein's Special Relativity (1905)](../../../history-of-science/06-RELATIVITY-QUANTUM-REVOLUTION.md) | The Library of Congress lists *On the Electrodynamics of Moving Bodies* separately from Einstein's paper on a body's inertia and energy content. Both appeared in 1905, but they make different arguments. |
| [07 · Layer 2: Darwin and Wallace — Natural Selection](../../../history-of-science/07-BIOLOGY-REVOLUTION.md) | The Linnean Society presentation on 1 July 1858 brought together Wallace's essay and material Darwin had written earlier. Darwin's *On the Origin of Species* followed as a separate publication in 1859. |
| [08 · Layer 2: Post-WWII Physics Funding](../../../history-of-science/08-BIG-SCIENCE.md) | The CERN Convention, signed by 12 founding states in 1953, entered into force on 29 September 1954. It provides a dated example of how states organized long-term support for a shared research institution. |
| [09 · Layer 1: The Statistical Foundation of the Problem](../../../history-of-science/09-CONTEMPORARY-SCIENCE.md) | The Open Science Collaboration reported 100 replication attempts involving studies from three psychology journals. Its 36% replication significance figure is one outcome measure for that sample and study design. |

## Sixteenth rollout module · Geology

Nine sourced drafts join the overview and plate-tectonics pilot guides.
All eleven render inline citations and bibliography entries, bringing
local Markdown-renderer coverage to 234 numbered guides. The module passed
eleven literal round trips, twelve MDCROP views, and FLETCH validation with
zero findings. The overview now uses the rounded Cambrian boundary age from
the cited December 2024 chart, consistent with the Geologic Time guide.
The earthquake guide distinguishes the event's magnitude from local shaking
and gives the approximate energy ratio without unsupported equivalences.
Independent review, external reader tasks, and the remaining claims are open.

| Guide and section | Claim checked |
| --- | --- |
| [01 · Silicate Structure — The Fundamental Framework](../../../geology/01-MINERALS.md) | The silicon–oxygen tetrahedron is the structural unit for the silicates discussed here. Olivine has isolated tetrahedra, while minerals such as pyroxenes and micas link tetrahedra into chains or sheets. |
| [02 · Bowen's Reaction Series — Crystallization Order](../../../geology/02-IGNEOUS-ROCKS.md) | Bowen's series describes a typical order of crystallization as magma cools. The minerals that can form also depend on the composition of the melt. |
| [03 · Clastic Sedimentary Rocks — Grain Size Classification](../../../geology/03-SEDIMENTARY-ROCKS.md) | On the Udden–Wentworth scale, sand spans approximately 0.063 to 2 mm. Grain size narrows the classification, while the rounding of gravel-size clasts distinguishes conglomerate from breccia. |
| [04 · Metamorphic Facies — Mineral Assemblage Stability Fields](../../../geology/04-METAMORPHIC-ROCKS.md) | A metamorphic facies groups assemblages compatible with a range of pressures and temperatures. Rocks with different starting compositions can contain different minerals within the same facies. |
| [06 · Earthquake Magnitude Scales](../../../geology/06-EARTHQUAKES-VOLCANOES.md) | Magnitude estimates the size of an earthquake at its source. Shaking intensity describes its effects at a location and can vary across the affected area. |
| [07 · The Geologic Time Scale — Calibrated](../../../geology/07-GEOLOGIC-TIME.md) | The December 2024 chart puts the base of the Cambrian at about 538.8 Ma. For the Phanerozoic and Ediacaran, designated stratigraphic reference points define unit boundaries while the numerical ages can be recalibrated. |
| [08 · Ore Deposit Classification](../../../geology/08-ECONOMIC-GEOLOGY.md) | The USGS porphyry copper model describes features such as host intrusions, alteration, and mineralization for resource assessment. Use these characteristics together when comparing an occurrence with the model. |
| [09 · Glacial Geology](../../../geology/09-SURFICIAL-GEOLOGY.md) | Glaciers can erode broad U-shaped valleys. A hanging valley can remain where a smaller tributary glacier joined a main glacier that cut its valley deeper. |
| [10 · Mars — A Planet That Had It All](../../../geology/10-PLANETARY-GEOLOGY.md) | Perseverance images of layered deposits at Jezero provide evidence of sediment deposited where a river entered an ancient lake. The interpretation draws on the arrangement of the layers seen in the delta exposures. |

## Seventeenth rollout module · Optics

Seven sourced drafts join the Geometric Optics pilot. All eight guides
render inline citations and bibliography entries, bringing local
Markdown-renderer coverage to 241 numbered guides. Eight literal round trips
and nine MDCROP views passed, with zero FLETCH findings.

Python 3.12 checks gave the expected first single-slit minimum, 25%
transmission for unpolarized light through two ideal polarizers at 45°
relative orientation, a Rayleigh estimate of about 240 nm for 550 nm light
and NA 1.4, and 1% transmission at absorbance 2. Independent review, external
reader tasks, and remaining guide examples are open.

| Guide | Claim checked |
| --- | --- |
| [Overview](../../../optics/00-OVERVIEW.md) | Stated the vacuum wavelength–frequency relation and qualified the visible band limits. |
| [Wave Optics](../../../optics/02-WAVE-OPTICS.md) | Distinguished the Fourier transform for field amplitude from its squared magnitude for intensity. |
| [Polarization](../../../optics/03-POLARIZATION.md) | Scoped Malus’s law to polarized input on an ideal analyzer and described the initial loss for unpolarized input. |
| [Laser Physics](../../../optics/04-LASER-PHYSICS.md) | Scoped the Boltzmann population comparison to equal degeneracy and thermal equilibrium. |
| [Photonic Devices](../../../optics/05-PHOTONIC-DEVICES.md) | Defined responsivity with a wavelength, a power reference, and a linear response range. |
| [Imaging Systems](../../../optics/06-IMAGING-SYSTEMS.md) | Scoped the Rayleigh estimate to diffraction-limited lateral point images. |
| [Spectroscopy](../../../optics/07-SPECTROSCOPY.md) | Stated the beam and medium conditions for Beer–Lambert and qualified the interpretation of transmission losses. |

## Eighteenth rollout module · Linguistics

Nine sourced drafts join the overview pilot. All ten guides render inline
citations and bibliography entries, bringing local Markdown-renderer coverage
to 250 numbered guides. Ten literal round trips and eleven MDCROP views passed
with zero FLETCH findings. A Python 3.12 CKY fixture accepted one in-grammar
sentence and rejected a reordered sentence and an out-of-vocabulary sentence.
Independent review, external reader tasks, and remaining examples are open.

| Guide | Claim checked |
| --- | --- |
| [Phonetics and Phonology](../../../linguistics/01-PHONETICS-PHONOLOGY.md) | Used the IPA's official chart to source the organization of symbols and the use of diacritics. |
| [Morphology](../../../linguistics/02-MORPHOLOGY.md) | Grounded segmentation in recurring pairs of form and meaning or grammatical function. |
| [Syntax](../../../linguistics/03-SYNTAX.md) | Clarified what a successful substitution shows and why a failed substitution alone is inconclusive. |
| [Semantics](../../../linguistics/04-SEMANTICS.md) | Stated compositionality and flagged the dependence on definitions of structure and context. |
| [Pragmatics](../../../linguistics/05-PRAGMATICS.md) | Distinguished contextual inference and cancellation in conversational implicature. |
| [Historical Linguistics](../../../linguistics/06-HISTORICAL-LINGUISTICS.md) | Explained the role of recurring sound correspondences in the comparative method. |
| [Language Acquisition](../../../linguistics/07-LANGUAGE-ACQUISITION.md) | Distinguished approximate developmental milestones from the age and conditions in a particular experimental study. |
| [Sociolinguistics](../../../linguistics/08-SOCIOLINGUISTICS.md) | Scoped the department-store comparison to the stores and elicitation conditions Labov used. |
| [Computational Linguistics](../../../linguistics/09-COMPUTATIONAL-LINGUISTICS.md) | Scoped the CKY sentence-length bound to a fixed Chomsky normal form grammar. |

## Nineteenth rollout module · Typography

Ten sourced drafts join the movable-type pilot. All eleven render inline
citations and bibliography entries, bringing local Markdown-renderer
coverage to 260 numbered guides. Eleven literal round trips and twelve
MDCROP views passed with zero FLETCH findings. Reading the installed Windows
Arial font's `head` table returned 2,048 design units per em, which demonstrates
why the guide now treats 1,000 as an example. Independent review and external
reader tasks remain open.

| Guide | Claim checked |
| --- | --- |
| [Overview](../../../typography/00-OVERVIEW.md) | Framed Vox–ATypI as historical vocabulary with limited script coverage. |
| [Writing Systems](../../../typography/01-WRITING-SYSTEMS.md) | Anchored early administrative writing in a dated clay tablet. |
| [Movable Type](../../../typography/02-GUTENBERG-MOVEABLE-TYPE.md) | Replaced generalizations about East Asian publishing economics with a sourced account of coexisting technologies. |
| [Typeface Anatomy](../../../typography/03-TYPEFACE-ANATOMY.md) | Sourced OpenType's per-font units-per-em field. |
| [Type Classification](../../../typography/04-TYPE-CLASSIFICATION.md) | Corrected the status of Vox–ATypI after the 2021 withdrawal. |
| [Hot Metal](../../../typography/05-HOT-METAL.md) | Checked Linotype's use of assembled matrices to cast a single line slug. |
| [Phototypesetting](../../../typography/06-PHOTOTYPESETTING.md) | Sourced the negative glyph images on the Photon glass disc. |
| [Digital Fonts](../../../typography/07-DIGITAL-FONTS.md) | Specified the outline tables and distinguished the file format from layout behavior. |
| [Layout and Readability](../../../typography/08-LAYOUT-READABILITY.md) | Scoped WCAG 2.2's visual presentation limits to its Level AAA criterion. |
| [Variable Fonts](../../../typography/09-VARIABLE-FONTS.md) | Distinguished axis and instance metadata from other tables' variation data. |
| [Type Industry](../../../typography/10-TYPE-INDUSTRY.md) | Corrected the OFL summary on notices and Reserved Font Names. |

## Twentieth rollout module · Photography

Nine sourced drafts join the Film Chemistry pilot. All ten render inline
citations and bibliography entries, bringing local Markdown-renderer coverage
to 269 numbered guides. A Python 3.12 check verified that closing the aperture
one stop and doubling shutter time preserve exposure value. It also verified
that changing from a nominal f/2.8 to a measured T3.2 indicates transmission
loss. Independent review and external reader tasks remain open.

| Guide | Claim checked |
| --- | --- |
| [Overview](../../../photography/00-OVERVIEW.md) | Distinguished aperture and shutter exposure from the digital ISO setting and corrected the description of EV. |
| [Optics and Lenses](../../../photography/01-OPTICS-LENSES.md) | Scoped the use of nominal f-number, working f-number, and measured transmission. |
| [Darkroom](../../../photography/03-DARKROOM.md) | Sourced comparison of test-strip exposures after processing under viewing light. |
| [Color Photography](../../../photography/04-COLOR-PHOTOGRAPHY.md) | Sourced the layer sensitivity and dye pairs in a Kodak color-negative example. |
| [Camera Technology](../../../photography/05-CAMERA-TECHNOLOGY.md) | Linked the pentaprism and quick-return mirror to the documented Nikon F example. |
| [Digital Sensors](../../../photography/06-DIGITAL-SENSORS.md) | Checked the Bayer array's sampling arrangement against the patent. |
| [Digital Workflow](../../../photography/07-DIGITAL-WORKFLOW.md) | Distinguished mosaic from demosaiced linear DNG and code count from usable dynamic range. |
| [Computational Photography](../../../photography/08-COMPUTATIONAL-PHOTOGRAPHY.md) | Distinguished radiance recovery from display tone mapping. |
| [History](../../../photography/09-HISTORY-ARC.md) | Used the holding institution's date range and removed an unsupported exposure duration. |

## Twenty-first rollout module · Papermaking

Nine sourced drafts join the overview pilot. All ten render inline citations
and bibliography entries, bringing local Markdown-renderer coverage to 278
numbered guides. Ten literal round trips and eleven MDCROP views passed with
zero FLETCH findings. The Raw Materials guide links to the Sustainability guide's
recycling-rate methodology. Independent review, external reader checks, and the
remaining illustrative figures and examples are open.

| Guide | Claim checked |
| --- | --- |
| [History](../../../papermaking/01-HISTORY.md) | Distinguished Cai Lun's recorded presentation from earlier archaeological paper. |
| [Raw Materials](../../../papermaking/02-RAW-MATERIALS.md) | Sourced the main constituents of wood cell walls and linked readers to recycling-rate definitions. |
| [Kraft Process](../../../papermaking/03-KRAFT-PROCESS.md) | Sourced black liquor as a byproduct and the purpose of the recovery system. |
| [Paper Machine](../../../papermaking/04-PAPER-MACHINE.md) | Distinguished sheet formation by drainage from subsequent pressing and drying. |
| [Paper Chemistry](../../../papermaking/05-PAPER-CHEMISTRY.md) | Distinguished internal sizing from treatment after sheet formation. |
| [Archival Paper](../../../papermaking/06-ARCHIVAL-PAPER.md) | Replaced unsupported lifetime promises and mixed requirements with edition-specific references for ISO and ANSI/NISO. |
| [Specialty Papers](../../../papermaking/07-SPECIALTY-PAPERS.md) | Used a published filter specification to explain an operational measurement definition. |
| [Digital Disruption](../../../papermaking/08-DIGITAL-DISRUPTION.md) | Removed an office-paper time series that mixed global production and domestic demand. |
| [Sustainability](../../../papermaking/09-SUSTAINABILITY.md) | Replaced incomparable recycling percentages with a dated U.S. estimate, ranges, and methodology. |

## Twenty-second rollout module · Glassmaking

Ten sourced drafts join the Glass Science pilot. All eleven render inline
citations and bibliography entries, bringing local Markdown-renderer coverage
to 288 numbered guides. Eleven literal round trips and twelve MDCROP views
passed, with zero FLETCH findings. A Python 3.12 check distinguished the glass–air and
core–cladding critical angles and confirmed the numerical aperture for an
example step-index fiber in air. The safety-glass guide now scopes the U.S.
federal rule to listed architectural products and corrects the glass type
covered by BS EN 14179-1. Independent review and external reader tasks are open.

| Guide and section | Claim checked |
| --- | --- |
| [00 · Three Main Glass Families](../../../glassmaking/00-OVERVIEW.md) | Commercial glass is grouped by composition for a purpose, such as comparing manufacturing processes. Soda-lime, borosilicate, and fused silica are common examples, rather than an exhaustive classification. |
| [02 · Silica Sand](../../../glassmaking/02-RAW-MATERIALS.md) | In conventional soda-lime glassmaking, sand supplies silica and the batch can also include limestone, soda ash, and recycled glass. Batch ingredients and the oxide composition of the finished glass describe different things. |
| [03 · Glass Blowing — Offhand and Mold](../../../glassmaking/03-FORMING-TECHNIQUES.md) | Blown glass starts with an inflated gather on a blowpipe. A mold can constrain the outer form, while free-blown work develops the form without that mold. |
| [04 · Float Process Details](../../../glassmaking/04-FLOAT-GLASS.md) | In the float process, a glass ribbon forms on a bath of molten tin. The ribbon then passes through controlled cooling in an annealing lehr. |
| [05 · Borosilicate Glass](../../../glassmaking/05-SPECIALTY-GLASS.md) | For one commercial borosilicate glass, SCHOTT reports a mean linear thermal expansion coefficient of 3.25 × 10⁻⁶ K⁻¹ from 20 to 300 °C. Treat that value as specific to the grade and temperature interval. |
| [06 · Tempered (Toughened) Glass](../../../glassmaking/06-SAFETY-GLASS.md) | Tempered describes a treatment. For glazing in a covered U.S. architectural product, verify the applicable impact-test requirements and the product's evidence of conformity. |
| [07 · Total Internal Reflection (TIR) — The Physics](../../../glassmaking/07-OPTICAL-FIBER.md) | Fiber guidance depends on the core–cladding interface. The core has the higher refractive index, so the relevant critical angle inside the fiber differs from the one calculated for glass against air. |
| [08 · Core-Formed Glass (~1,550 BCE – 100 BCE, then revival)](../../../glassmaking/08-HISTORICAL-GLASSMAKING.md) | The Met places early core-formed and cast glass vessels in Egypt and Mesopotamia by the fifteenth century BCE. This dates evidence for vessels and should be distinguished from the history of glass beads or other small objects. |
| [09 · Medieval Stained Glass](../../../glassmaking/09-ART-GLASS.md) | Medieval stained-glass windows combined cut pieces of colored and painted glass held by shaped lead strips called cames. The painted decoration and the lead network contribute different parts of the design. |
| [10 · Glazier](../../../glassmaking/10-GLASS-TRADES.md) | The U.S. Bureau of Labor Statistics describes glaziers as workers who install glass in building fixtures such as windows and skylights. Their duties can include removing existing glass and fitting new panes into prepared frames. |

## Twenty-third rollout module · Computing Pioneers

Eight sourced drafts join the overview and Early Computers pilot guides.
All ten render inline citations and bibliography entries, bringing local
Markdown-renderer coverage to 296 numbered guides. Ten literal round trips
and eleven MDCROP views passed, with zero FLETCH findings. A Python 3.12
calculation verified the guide's illustrative capacity of 33.9 kbit/s for
3,400 Hz and 30 dB under the stated noise model. Independent claim review
and external reader tasks remain open.

| Guide | Claim checked |
| --- | --- |
| [Mechanical Era](../../../computing-pioneers/01-MECHANICAL-ERA.md) | Distinguished Babbage's table-making and programmable designs. |
| [Theory Foundations](../../../computing-pioneers/02-THEORY-FOUNDATIONS.md) | Distinguished the 1936 paper's terminology from the modern halting-problem presentation and removed a misleading description of early stored-program hardware. |
| [Information Theory](../../../computing-pioneers/04-INFORMATION-THEORY.md) | Specified the channel model for the capacity formula and removed a universal modem ceiling claim. |
| [Programming Languages](../../../computing-pioneers/05-PROGRAMMING-LANGUAGES.md) | Qualified A-0's place in early compiler history and described its relation to existing routines. |
| [Algorithms and Complexity](../../../computing-pioneers/06-ALGORITHMS-COMPLEXITY.md) | Separated the two graph problems in Dijkstra's 1959 paper. |
| [Systems and Operating Systems](../../../computing-pioneers/07-SYSTEMS-OS.md) | Used the 1974 Unix paper as a description of the file system, processes, and command interface. |
| [Personal Computing](../../../computing-pioneers/08-PERSONAL-COMPUTING.md) | Distinguished the 1968 NLS demonstration and Alto research prototype from commercial interfaces. |
| [Internet and Web](../../../computing-pioneers/09-INTERNET-WEB.md) | Distinguished Berners-Lee's original proposal from the first working CERN site. |

## Twenty-fourth rollout module · Ornithology

Eight sourced drafts join the overview and Avian Evolution pilot guides.
All ten render inline citations and bibliography entries, bringing local
Markdown-renderer coverage to 304 numbered guides. Fixed missing opening
fences in Breeding and Biogeography that swallowed prose and citations.
Ten literal round trips and eleven MDCROP views passed with zero FLETCH
findings. The generated files match the validated backfill output.
Independent claim review and external reader checks remain open.

| Guide | Claim checked |
| --- | --- |
| [Flight Mechanics](../../../ornithology/02-FLIGHT-MECHANICS.md) | Removed the longer-path explanation of lift and related pressure forces to momentum change. |
| [Systematics](../../../ornithology/03-SYSTEMATICS.md) | Qualified early Neoavian relationships by dataset and genomic region. |
| [Migration](../../../ornithology/04-MIGRATION.md) | Scoped stellar orientation evidence to indigo buntings in the tested conditions. |
| [Song and Communication](../../../ornithology/05-SONG-COMMUNICATION.md) | Sourced evidence for learned dialects in white-crowned sparrows. |
| [Breeding](../../../ornithology/06-BREEDING.md) | Distinguished social pairing from genetic parentage and noted variation among species. |
| [Ecology and Foraging](../../../ornithology/07-ECOLOGY-FORAGING.md) | Scoped resource partitioning to the observed warblers and study sites. |
| [Biogeography](../../../ornithology/08-BIOGEOGRAPHY.md) | Explained equilibrium richness with ongoing turnover and removed an inaccurate queueing analogy. |
| [Conservation](../../../ornithology/09-CONSERVATION.md) | Scoped the 1970–2017 decline estimate to net individual abundance in the United States and Canada. |

## Twenty-fifth rollout module · Mathematics

Seven new sourced drafts join the overview pilot. All eight rendered inline
citation links and bibliography entries locally. The rollout remains open for
the other Mathematics guides, independent claim review, and reader tasks.

| Guide | Claim checked |
| --- | --- |
| [Power Series](../../../mathematics/04-POWER-SERIES.md) | Distinguished smoothness from equality with a Taylor series and identified the remainder check. |
| [Linear Algebra](../../../mathematics/06-LINEAR-ALGEBRA.md) | Tied uniqueness of least-squares coefficients to independent columns. |
| [Probability](../../../mathematics/11-PROBABILITY.md) | Scoped countable additivity to disjoint measurable events. |
| [Optimization](../../../mathematics/15-OPTIMIZATION.md) | Distinguished the local-to-global property and uniqueness from attainment. |
| [Information Theory](../../../mathematics/16-INFORMATION-THEORY.md) | Sourced the finite discrete entropy convention and its units. |
| [Numerical Methods](../../../mathematics/19-NUMERICAL-METHODS.md) | Explained how subtraction can expose existing rounding errors. |
| [Statistics](../../../mathematics/20-STATISTICS.md) | Scoped the Cramér–Rao bound to its regularity conditions and the information sum to IID samples. |

Seven further guides passed local citation and bibliography rendering,
bringing the Mathematics module to 15 of 25 sourced guides. This pass
focused on the conditions readers need to apply the results.

| Guide | Claim checked |
| --- | --- |
| [Gradient: ∇f](../../../mathematics/01-VECTOR-CALC.md) | For a differentiable scalar field, the directional derivative is the dot product of the gradient with a unit direction. The gradient gives a unique direction of steepest increase where it is nonzero [@openstaxGradient]. |
| [Divergence Theorem](../../../mathematics/02-INTEGRAL-THEOREMS.md) | For a continuously differentiable vector field on a region with a piecewise smooth closed boundary, the theorem equates the volume integral of divergence with flux through the outward-oriented boundary [@openstaxDivergence]. |
| [1. The Unit Circle — The Only Definition That Matters](../../../mathematics/03-TRIG.md) | On the unit circle, cosine is the horizontal coordinate and sine is the vertical coordinate. The identity sin² θ + cos² θ = 1 follows from the equation of the circle [@openstaxUnitCircle]. |
| [1. First-Order ODEs](../../../mathematics/07-DIFFEQ.md) | For an initial-value problem y′ = f(x,y), continuity of f and its partial derivative with respect to y near the initial point is a sufficient condition for local existence and uniqueness. This local theorem leaves the maximal interval of the solution to be determined [@leblDiffyQs, §1.2.2]. |
| [4. Sampling Theorem (Nyquist-Shannon)](../../../mathematics/12-FOURIER.md) | Ideal uniform sampling permits exact reconstruction of a band-limited signal when the sampling rate exceeds twice the highest frequency present. Without the bandwidth condition, different continuous signals can produce the same samples [@mitSampling]. |
| [1. Definition and Region of Convergence](../../../mathematics/13-LAPLACE.md) | For the one-sided transform, piecewise continuity on finite intervals and an exponential-order bound at infinity are sufficient for convergence in a right half-plane. The bound gives a guaranteed region and may leave out other points where the integral converges [@leblDiffyQs, §6.1]. |
| [Holomorphic Functions: The Central Concept](../../../mathematics/14-COMPLEX-ANALYSIS.md) | Holomorphicity requires complex differentiability on an open set. When the real and imaginary parts have continuous first partial derivatives there, the Cauchy–Riemann equations are sufficient for holomorphicity [@dlmfComplexVariables, §1.10]. |

The remaining ten guides completed the initial citation pass for all 25
Mathematics guides. This batch covered cyclic groups, compactness and
homeomorphisms, tangent coordinates, the first fundamental form, formal
generating functions, Euclid's algorithm, continuity of measure, functors,
Hilbert space completeness, and Maschke's theorem. All 25 guides rendered
inline citation links and bibliography entries in local Markdown checks.
The full local MkDocs build rendered 2,485 numbered guides and indexed all
2,485 in search. The HTML audit found 328 with inline citations and matching
bibliography entries, leaving 2,157 without inline citations. The build
completed with link warnings. All 25 Mathematics source round trips passed,
with 26 valid MDCROP views and zero FLETCH findings.
Independent claim review and reader checks remain open.

## Twenty-sixth rollout module · Abstract Algebra

All eleven guides now render inline citations and bibliography entries in
local Markdown checks. The pass addresses the group isomorphism theorems,
Lagrange's theorem, normal subgroups, Cayley's theorem, quotient rings,
polynomial division, the finite Galois correspondence, Maschke's theorem,
modules over PIDs, functors, and minimum distance in linear codes.
The ring example now identifies the Gaussian integers, and the representation
guide clarifies that complete reducibility can fail in modular characteristic.
All eleven source round trips passed, with twelve valid MDCROP views and
zero FLETCH findings. The eleven new guides bring local citation rendering
coverage to 339 of 2,485, based on the last full-site audit and this module's
local rendering check.
Independent claim review and reader checks remain open.

## Twenty-seventh rollout module · Physics

All ten guides rendered claim-level citations and matching bibliography
entries locally. The pass covered the symmetry used in Gauss's law,
steady-current circulation, displacement current, vacuum plane waves,
generator phase, the ideal limit of flux freezing, phase separation in a
published liquid-metal cell, the photoelectric threshold, the oscillator
ground state, and the frame-dragging result from Gravity Probe B.
All ten source round trips passed, with eleven valid MDCROP views and zero
FLETCH findings. A local Markdown render against the frozen route inventory
counted 349 of 2,485 guides with inline citations and matching reference
entries. Independent claim review and reader checks remain open.

## Twenty-eighth rollout module · Astronomy

All thirteen guides rendered inline citations and matching reference entries.
This pass covered annual parallax, axial and climatic precession, Kepler's
third law, stellar evolutionary tracks, Planck's model-dependent Hubble
constant, the Milky Way rotation curve, condensation in the solar nebula,
seismic shadow patterns, transit depths, comet activity, and the
interpretation of candidate biosignatures. The frozen inventory's local
Markdown audit now counts 362 of 2,485 guides with matching inline citations
and reference entries. All thirteen source round trips passed, with fourteen
valid MDCROP views and zero FLETCH findings. Independent claim review and
reader checks remain open.

## Twenty-ninth rollout module · Physicists and Astronomers

All ten guides rendered inline citations and matching bibliography entries
in local checks. The pass reused historical records for Copernicus, Newton,
Maxwell, and Einstein, added the Carnot cycle, three Nobel lectures, and
Rubin and Ford's Andromeda paper, and corrected the Venus discussion to show
why the observations ruled out the Ptolemaic arrangement while remaining
compatible with the Tychonic system. All ten source round trips passed, with
eleven valid MDCROP views and zero FLETCH findings. This brings local citation
rendering coverage to 372 of 2,485 based on the prior inventory audit and this
module's rendering check. Independent claim review and reader checks remain open.

## Thirtieth rollout module · Chemistry

All twelve guides rendered inline citations with matching bibliography
entries. The pass covered ACS curriculum coverage, crystal-field splitting,
buffer capacity, retrosynthetic reasoning, standard-addition calibration,
chromatographic plate height, proton integration, Beer–Lambert conditions,
Bragg angles, chemical activity, the Hartree–Fock variational bound, and
expanded measurement uncertainty. All twelve source round trips passed,
with thirteen valid MDCROP views and zero FLETCH findings. The local Markdown
audit across the frozen inventory found 384 of 2,485 guides with inline
citations and matching bibliography entries. Independent claim review and
reader checks remain open.

## Thirty-first rollout module · Topology

All eleven guides rendered inline citations with matching bibliography entries
and passed their source round trips. The pass covered bases, compactness,
connectedness, the fundamental group, homology and cup products, smooth chart
transitions, and persistence. All twelve MDCROP views passed, with zero FLETCH
findings. The prior inventory audit and these eleven local checks bring
coverage to 395 of 2,485 guides. Independent claim review and reader checks
remain open.

## Thirty-second rollout module · Complex Analysis

All ten guides rendered inline citations with matching bibliography entries.
The pass covered Cauchy's formula and estimates, the Cauchy–Riemann
conditions, residues, conformality, holomorphic chart transitions,
meromorphic functions, the identity theorem, harmonic means, and the
Laplace inversion contour. All ten source round trips passed, with eleven
valid MDCROP views and zero FLETCH findings. The prior inventory audit and subsequent module
checks bring local citation rendering coverage to 405 of 2,485 guides.
Independent claim review and reader checks remain open.

## Thirty-third rollout module · Number Theory

All eleven guides rendered inline citations with matching bibliography entries
and passed their source round trips. The pass covered Bézout's identity,
congruences, primitive roots, quadratic reciprocity, linear Diophantine
equations, ideal factorization, the zeta Euler product and zeros, Miller–Rabin,
and the distinction between RSA primitives and encryption schemes. Twelve
MDCROP views passed, with zero FLETCH findings. The prior inventory audit and
subsequent module checks bring local citation rendering coverage to 416 of
2,485 guides. Independent claim review and reader checks remain open.

## Thirty-fourth rollout module · Numerical Methods

All ten guides rendered inline citations and matching bibliography entries
and passed their source round trips. Eleven MDCROP views passed with zero
FLETCH findings. The pass covered conditioning and error, power iteration,
interpolation, quadrature, Euler's method, the CFL condition, Newton steps,
and reproducible computing. The previous inventory audit and subsequent
module checks bring local citation rendering coverage to 426 of 2,485.
Independent claim review and reader checks remain open.

## Full-site checkpoint after Numerical Methods

A fresh local MkDocs build completed with link warnings. The rendered
citation audit found 426 cited guides and 2,059 without generated inline
citations. Against the frozen inventory, 400 guides gained citations,
none lost them, and no numbered route was added or retired. All 2,485
routes were indexed in MkDocs search. The rendered home page linked to
Guides, and its 242 module pages linked to exactly the 2,485 baseline routes.
The public project homepage returned HTTP 200 and its Guides route
returned HTTP 404. Public browse and search verification remain open.

## Thirty-fifth rollout module · Combinatorics

All ten guides rendered inline citations with matching bibliography entries
and passed their source round trips. Eleven MDCROP views passed with zero
FLETCH findings. The pass covered bijections, counting rules, the binomial
theorem, generating functions, inclusion–exclusion, the Fibonacci recurrence,
the pigeonhole principle, Catalan paths, the first-moment method, and Turán's
theorem. The last full-site audit and this module check give local rendering
evidence for 436 of 2,485 guides. Independent review and reader checks remain
open.

## Thirty-sixth rollout module · Graph Algorithms

All ten guides rendered inline citations and matching bibliography entries.
The cited material includes graph representation costs, traversal and
shortest paths, spanning-tree cuts, strongly connected components, max flow,
vertex cover, the Laplacian, and Euler's formula. Converted malformed
overview and max-flow diagrams into prose to clear the source check. All ten
source round trips passed, with eleven valid MDCROP views and zero FLETCH
findings. Local citation rendering coverage is now 446 of 2,485 guides.
Independent review and reader checks remain open.

## Thirty-seventh rollout module · Game Theory

All six guides rendered inline citations and matching bibliography entries.
The pass sourced claims about game representations, Nash equilibrium,
subgame perfection, dominant-strategy revelation, the Shapley value, and
evolutionary stability. All six source round trips and seven MDCROP views
passed with zero FLETCH findings. Local citation rendering coverage is now
452 of 2,485 guides. Independent review and reader checks remain open.

## Thirty-eighth rollout module · Games History

All nine guides rendered inline citations and matching bibliography entries.
Sources include museum collection records, a study of the Royal Game of Ur
tablet, tournament results, the snooker governing body's history, and the
Computer History Museum's Spacewar! restoration material. All nine source
round trips passed, with ten valid MDCROP views and zero FLETCH findings.
Local citation rendering coverage is now 461 of 2,485 guides. Independent
review and reader checks remain open.

## Thirty-ninth rollout module · Graphic Design

All ten guides rendered inline citations and matching bibliography entries.
The pass sourced Bauhaus chronology, Helvetica and IBM identity artifacts,
CSS Grid behavior, OpenType pair positioning, PostScript history, and WCAG
criteria for contrast and use of color. All ten round trips and eleven
MDCROP views passed with zero FLETCH findings. Local citation rendering
coverage is now 471 of 2,485 guides. Independent review and reader checks
remain open.

## Fortieth rollout module · Cartography

All eleven guides rendered inline citations and matching bibliography entries.
The pass covered historical maps and charts, projection trade-offs,
height datums, choropleth denominators, Landsat, CRS assignment, GPS
Selective Availability, and color schemes. All eleven source round trips
passed with twelve valid MDCROP views and zero FLETCH findings. Local
citation rendering coverage is now 482 of 2,485 guides. Independent review
and reader checks remain open.

## Forty-first rollout module · Oceanography

All twelve guides rendered inline citations and matching bibliography entries.
The pass covered seawater density, overturning circulation, tides, upwelling,
seafloor spreading, vent ecosystems, carbonate chemistry, primary production,
estuaries, sea-level rise, and Argo observations. All twelve source round
trips and thirteen MDCROP views passed with zero FLETCH findings. Local
citation rendering coverage is now 494 of 2,485 guides. Independent review
and reader checks remain open.

## Forty-second rollout module · Meteorology

All ten guides rendered inline citations and matching bibliography entries.
The pass covered the troposphere, CAPE, geostrophic wind, frontal boundaries,
pressure systems, warm-rain formation, supercell structure, ensembles,
radiosondes, and ENSO. All ten source round trips and eleven MDCROP views
passed with zero FLETCH findings. Local citation rendering coverage is now
504 of 2,485 guides. Independent review and reader checks remain open.

## Forty-third rollout module · Hydrology

All ten guides rendered inline citations and matching bibliography entries.
The pass covered water budgets, unit hydrographs, watershed delineation,
Darcy flow, uniform channel flow, lake and reservoir storage, nutrient
pollution, flood frequency, and freshwater stress. All ten source round
trips and eleven MDCROP views passed with zero FLETCH findings. Local
citation rendering coverage is now 514 of 2,485 guides. Independent review
and reader checks remain open.

## Forty-fourth rollout module · Ecology

All ten guides rendered inline citations and matching bibliography entries.
The pass covered population growth, resource partitioning, primary
production, carbon cycling, succession, island biogeography, light in
aquatic systems, fire severity, and extinction-risk classifications. All ten
source round trips and eleven MDCROP views passed with zero FLETCH findings.

All ten Algorithms guides now cite MIT, Erickson, or Princeton for
algorithm analysis, design methods, data structures, substring search,
and complexity. Citation rendering detected a duplicate Erickson record.
The new duplicate was removed and the existing record's URL was updated.
All ten guides rendered citations and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.

All thirteen Animal Phylogeny guides now cite OpenStax for evidence of
ancestry and comparative animal traits. The reptiles and birds guide
clarifies that excluding birds makes the traditional reptile grouping
paraphyletic. Direct rendering verified citation links and returns. All
thirteen source round trips and fourteen MDCROP views passed with zero
FLETCH findings.

All ten Anthropology guides now cite sources for the four-field approach,
fossil evidence, participant observation, archaeological context, and
applied anthropology. After joining two wrapped citation locators, direct
rendering verified all citation links and returns. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings.

All eight Architecture guides now cite sources for spatial programming,
load paths, envelope and systems integration, form-finding, and sidewalk
design. Direct rendering verified citation links and bibliography returns.
Eight source round trips and nine MDCROP views passed with zero FLETCH
findings.

All ten Architecture History guides now cite documented sites or
heritage research, from ancient Rome and Gothic Chartres to the
Bauhaus, the Vanna Venturi House, and contemporary adaptive reuse.
Direct rendering verified citations and returns. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings.

All ten Artists and Architects guides now cite museum or heritage records
for works, exhibitions, and buildings. The pass reused existing bibliography
records and added the Art Institute's Seurat example. Direct rendering
verified the citations and returns. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings.

All eleven Behavioral Economics guides now cite research or public
reports for prospect theory, heuristics, mental accounting, social
preferences, discounting, defaults, market anomalies, and applied design.
Direct rendering verified citations and return links. Eleven source round
trips and twelve MDCROP views passed with zero FLETCH findings.

MDKIT and the matching MAXIM renderer now accept soft-wrapped citation
locators within a paragraph. Regression tests cover wrapping after the
comma and inside the locator, bibliography deduplication, and a paragraph
break that must remain literal. Six MDKIT tests and the MAXIM integration
test passed, and the two renderer files have matching hashes.

All ten Astrobiology guides now cite sources for habitability, hypotheses
about origins, biosignature interpretation, search coverage, mission goals,
and planetary protection. Direct rendering verified citations and returns.
Ten source round trips and eleven MDCROP views passed with zero FLETCH findings.
Local citation rendering coverage is now 524 of 2,485 guides. Independent
review and reader checks remain open.

## Forty-fifth rollout module · Botany

All ten guides rendered inline citations and matching bibliography entries.
The pass covered plant organ systems, cellulose walls, root hairs, secondary
growth, photosynthesis, pollination, succession, biomes, trichomes, and
maize domestication. All ten source round trips and eleven MDCROP views
passed with zero FLETCH findings. Local citation rendering coverage is now
534 of 2,485 guides. Independent review and reader checks remain open.

## Forty-sixth rollout module · Dendrology

All eleven guides rendered inline citations and matching bibliography entries.
The pass covered trophic budgets, wood anatomy and moisture, cross-dating,
succession, canopy structure, shelterwood regeneration, forest valuation,
and forest land-use definitions. All eleven source round trips and twelve
MDCROP views passed with zero FLETCH findings. Local citation rendering
coverage is now 545 of 2,485 guides. Independent review and reader checks
remain open.

## Forty-seventh rollout module · Evolutionary Biology

All ten guides rendered inline citations and matching bibliography entries.
The pass covered natural selection, Hardy–Weinberg expectations, molecular
clock calibration, reproductive isolation, reading trees, developmental
regulation, sexual selection, coevolution, and adaptive radiation. All ten
source round trips and eleven MDCROP views passed with zero FLETCH findings.
Local citation rendering coverage is now 555 of 2,485 guides. Independent
review and reader checks remain open.

## Forty-eighth rollout module · Epigraphy

All ten guides rendered inline citations and matching bibliography entries.
The pass covered editorial restorations, Bisotun, Latin inscription catalogs,
the Rosetta Stone, Maya readings, the Younger Futhark, Harappan objects,
church graffiti, and reflectance imaging. All ten source round trips and
eleven MDCROP views passed with zero FLETCH findings. Local citation
rendering coverage is now 565 of 2,485 guides. Independent review and reader
checks remain open.

## Forty-ninth rollout module · Archaeology

All ten guides rendered inline citations and matching bibliography entries.
The pass covered excavation context, radiocarbon calibration, XRF surface
measurements, Neolithic Anatolia, Mesopotamian accounts, Pompeii after the
eruption, medieval settlement, plantation archaeology, and Binford's
processual approach. All ten source round trips and eleven MDCROP views
passed with zero FLETCH findings. Local citation rendering coverage is now
575 of 2,485 guides. Independent review and reader checks remain open.

## Fiftieth rollout module · Ceramics

All eleven guides rendered inline citations and matching bibliography entries.
The pass covered ceramic bodies, porcelain, slip casting, kiln cones, glaze
appearance, slip and tin-glaze decoration, Jingdezhen, alumina, the Leach
Pottery, and ceramic trades. All eleven source round trips and twelve
MDCROP views passed with zero FLETCH findings. Local citation rendering
coverage is now 586 of 2,485 guides. Independent review and reader checks
remain open.

## Pages build verification

The Pages workflow now checks the rendered Guide directory and the MkDocs
search index before uploading the site artifact. It also publishes citation
coverage and the uncited guide queue as a workflow artifact. The check
passed locally against the existing 426-guide citation checkpoint, covering
both the 2,485 rendered guide routes and the 242 directory module pages.
Fixtures verified rejection of a missing guide link and a missing search
entry. The workflow change is local and has yet to run on GitHub Pages.

After deployment, the workflow now fetches the home page, directory,
AI Engineering module list, Agents guide, and public MkDocs search index
from the actual Pages URL. It checks the browse links, return link, and
Agents search-index entry. Those assertions passed against the rendered
local artifact and failed when its home page lacked the directory link.
The deployed check is pending a Pages run and complements broader reader
and Explore checks.

The Playwright suite now exercises the Guides tab on desktop and the
navigation drawer on mobile. Both cases follow the AI Engineering module
list to Agents, then follow the return link. The two cases passed with
Playwright 1.58.2 at 1,280 and 390 CSS pixels against the local 426-citation
build. This verifies browser navigation locally. Public verification and
independent reader checks remain open.

The browser suite also exercises Enter on focused citation and footnote
links and on their return links using the Raft authoring example. Both
viewport cases passed alongside the two directory cases on the local
build. The test checks fragment navigation after keyboard activation.

The rendered citation audit also checks that each citation occurrence has
exactly one return link from its own bibliography entry. The 426-citation
site checkpoint passed and an intentionally misdirected return link failed.

A fresh local MkDocs build passed the full rendered citation and directory
audit. All 2,485 guides appeared in both the directory's 242 module lists and
the search index. Of those guides, 586 had inline citations and 1,899 had
none. The build reported unresolved links in the bill of materials and Atlas
guides. Claim-level review and public deployment remain open.

Eight Atlas guides had 16 links to planned pages that do not yet exist.
Fifteen now point to published-in-the-build guides on the same topics. The
mountain-passes plate remains marked as planned in text. All 15 destinations,
including the magnetic declination section, resolved in the local build.

The bill of materials listed 99 nonexistent files across 12 biographical
modules alongside their current guides. Those stale entries were removed,
two omitted guides were added, and the module counts were recalculated.
Every current numbered guide in the 12 modules resolved in the local build.
The print summary now points online readers to the generated Guide directory.

The Geography climate-zones guide now cites Beck et al. for the Köppen–Geiger
classification and links readers to the paper's decision rules. The Af and
Am precipitation criteria were corrected and the C/D boundary convention
was made explicit. A direct MkDocs render verified both citation calls,
both return links, and their shared bibliography entry. Full-site counts
remain based on the previous build pending a fresh audit.

The Atlas biomes plate and the Geography biogeography and climate-zones
guides now cite Olson et al. for the terrestrial ecoregion framework. The
Atlas points readers to the paper's maps for boundaries, and Geography
explains why similar climates and biomes can span different realms. Direct
MkDocs rendering resolved the citation and bibliography entry in all three
guides. Independent review remains open.

The linked Geography and Oceanography guides now distinguish the surface
current from net Ekman transport, explain coastal upwelling, and cite NOAA.
The Atlas winds plate links directly to the transport section. Both guides
rendered their NOAA citations and bibliography entries locally, and the
target section anchor resolved in direct rendering.

The Atlas tectonics plate now describes the asthenosphere as mostly solid
rock that flows over geologic time and gives sourced examples of the three
basic plate motions. Direct MkDocs rendering verified both USGS citations,
their bibliography entries, and both return links.

The next full local MkDocs build and directory audit passed. All 2,485
guides remain indexed and reachable from 242 directory modules. Of these,
591 render inline citations and 1,894 still lack them. The build emitted no
Atlas or bill-of-materials link warnings after the fixes. It still reported
53 missing Cards navigation targets. Public deployment, claim-level review,
and independent reader checks remain open.

Cards navigation now generates all 53 volume pages from the bill of
materials. Each page links to the live module lists in the Guide directory.
MkDocs resolved all 53 menu items as pages, and the directory tests verified
their module links. The full local build verified the homepage Cards tab,
the 53 volume pages, and all 206 card-to-module links.

The Atlas watersheds plate now distinguishes coastal drainage from inland
drainage and uses Great Salt Lake as a sourced example. Direct rendering
verified the USGS citation and bibliography entry after the Cards build.

The Atlas soils plate and two Soil Science guides now cite the USDA soil
formation guide and soil order maps. The plate replaces fixed latitude bands
with examples of common settings for six soil orders. Direct rendering
verified bibliography entries and return links in all three guides.

The Atlas celestial navigation plate now distinguishes approximate true
north from magnetic north. The linked Cartography guide cites historical
research on chart rotation and presents the role of magnetic declination
as an interpretation. Direct MkDocs rendering verified the citations,
bibliographies, and existing cross-reference anchor in both guides.

The Atlas flyways plate now explains the difference between broad migration
corridors and the administrative flyways used in North America. It links to
the Ornithology stopover section, which now cites BirdLife for conservation
across the route. Both pages rendered their citations and bibliography
entries, and the target stopover anchor was verified.

The Atlas winds and grain plates now cite NOAA and FAO for the three-cell
circulation model and crop calendars. Meteorology's overview also cites
NOAA for the model. Direct rendering verified citations, bibliography
entries, and return links in all eight Atlas topic plates and the
Meteorology overview.

The Atlas overview now cites NASA for Earth's dimensions, tilt, and ocean
coverage. It links to all eight available topic plates and labels the
52-map outline as planned. A local MkDocs inventory and rendering check
verified inclusion, inline citations, and return links for all nine Atlas
pages, plus the eight links from the overview.

The Geography population guide now uses the UN's 2025 harmonized series
for city population shares and megacity counts. It explains why city and
official urban shares can differ. Local rendering verified two citation
calls, the shared bibliography entry, and both return links.

The Physical Geography guide now cites USGS for plate motions and the
asthenosphere, and USDA for soil formation. The plate section describes
continental collision in terms of crustal thickening and mountain building.
Local rendering verified all three citation links, references, and returns.

The Economic Geography guide now cites OECD Trade in Value Added and
uses a worked example to show why gross exports can count the same
component twice. Its smile-curve explanation is framed as a pattern to
check against product or industry evidence. Local rendering verified the
example, citation, bibliography entry, and return link.

The Geopolitics and Resources guide now dates its magnet rare-earth
shares and distinguishes mine output from refined output. It also identifies
the broader USGS mine production series and its units. Local rendering
verified both citations, bibliography entries, and return links.

The Geography overview now links all seven topic guides from its module
map. It cites the UN's megacity definition, and the Cultivator's Frame cites
USDA for soil formation. Direct rendering verified that all nine Geography
pages contain citation links and bibliography returns. Independent review
of the module's claims remains open.

Three more Soil Science pages now cite USDA NRCS for soil formation,
plant-available water capacity, and soil health principles. Direct MkDocs
rendering verified citations, bibliography entries, and return links in
the overview, water, and management guides.

The remaining Soil Science guides now cite sources for particle-size
distribution, cation exchange, the soil food web, nitrogen mineralization,
and water erosion. Direct MkDocs rendering verified at least one inline
citation, bibliography entry, and return link in each of the ten guides.
Claim-level independent review remains open.

A fresh full local build and audit verified the same 2,485 guide routes,
all searchable and reachable through 242 module pages. The build now has
614 guides with inline citations and 1,871 without. The gain of 23 comprises
seven Atlas, six Geography, and ten Soil Science pages. Every guide cited
in the prior 591-guide checkpoint still has citations. The public homepage
responded with HTTP 200 and the public Guides route returned HTTP 404.

Five further Mechanical Engineering guides now cite the first law of
thermodynamics, Bernoulli's assumptions, conduction through a slab,
fatigue test curves, and additive manufacturing. Direct rendering checked
citation links and bibliography returns across all six module guides.
The full-site count has not been rerun for these five additions.

Five Semiconductor Manufacturing guides now cite sources for wafer
preparation, deposition, reactive ion etching, process integration, and
in-process wafer inspection. Local rendering verified citation links,
bibliography entries, and return links for all five.

The remaining semiconductor guides now cite imec, NIST, and OECD on
gate-all-around scaling, chiplet packaging, and supply-chain stages.
The packaging example corrects its die-yield arithmetic and explains
pre-assembly selection. Local checks verified the calculation and citation
rendering across all ten Semiconductor Manufacturing guides.

Six Biology topic guides now cite OpenStax for enzyme action, membrane
structure, Mendelian inheritance, natural selection, ecosystem energy
flow, and homeostasis. Direct rendering verified inline citations,
bibliography entries, and returns in all seven Biology guides.

Six Logic guides now cite the Open Logic Project and the Stanford
Encyclopedia of Philosophy for validity, truth tables, quantifier order,
natural deduction, incompleteness, and modal semantics. Direct rendering
verified all six citation links, bibliography entries, and returns. Four
Logic guides remain without inline citations.

The four remaining Logic guides now cite sources for models of theories,
linear temporal operators, the halting problem, and Hoare triples. Direct
MkDocs rendering verified citations, bibliography entries, and returns
throughout all ten Logic guides. Independent claim review remains open.

Five Demography guides now cite the Census Bureau and UN Population
Division for population balance, period fertility, settlement definitions,
and projection methodology. The projection guide describes the 2024 methods
and labels its 2022 examples as historical. Direct rendering verified the
citations, bibliography entries, and return links in all five guides.

The remaining five Demography guides now cite ONS and United Nations
sources for period and cohort life expectancy, migrant stock, demographic
transition, population ageing, and the demographic dividend. Direct
rendering verified inline citations, bibliography entries, and return links
on all ten Demography guides.

Six Computer Graphics guides now cite the Khronos OpenGL Wiki and
Physically Based Rendering for the pipeline, fragments, ray tracing,
texture filtering, and RGB color spaces. Direct rendering verified their
citation links, bibliography entries, and returns.

The four remaining Computer Graphics guides now cite sources for normal
transforms, the rendering equation, indexed triangle meshes, and deferred
shading. The transform explanation distinguishes direction and normal
transforms under non-uniform scale. Direct rendering verified citations,
bibliography entries, and return links in all ten guides.

The ten Differential Geometry guides now cite sources for smooth charts,
tangent bundles, forms, metrics, connections, curvature, Lie groups,
principal bundles, and spacetime geodesics. Local direct rendering
verified inline citations, bibliography entries, and return links in every
guide. Independent claim review remains open.

All ten Variational Calculus guides now cite sources for functionals,
fixed-endpoint stationarity, constrained variations, mechanics, the
second variation, existence by the direct method, optimal control, and
variational inference. Direct rendering verified inline citations,
bibliography entries, and return links in each guide.

The next full local audit reported 683 of 2,485 guides with inline citations,
up 69 across Biology, Computer Graphics, Demography, Differential Geometry,
Logic, Mechanical Engineering, Semiconductor Manufacturing, and Variational
Calculus. All previous cited routes remained cited, and all 2,485 routes
remained linked and indexed across 242 modules. The refreshed queue contains
1,802 uncited guides.

Source custody checks ran for those eight modules plus Geography and Soil
Science. PROOF caught an overlong row in the Geography climate diagram.
After correcting it, all 92 round trips and 102 MDCROP views passed with
zero FLETCH findings. The diagram correction followed the full-site render.

All ten Accounting guides now cite the SEC, OpenStax, or PCAOB for
financial statement interpretation, accrual accounting, cost measures,
and audit scope. Direct rendering verified citation links and returns.
Three diagram connectors were adjusted after PROOF interpreted them as
table borders. Ten source round trips and eleven MDCROP views then
passed with zero FLETCH findings.

All ten Acoustics guides now cite sources for sound waves, hearing,
reverberation, building acoustics, musical resonance, transducers,
underwater propagation, ultrasound, and intensity levels. Direct
rendering verified citation links and returns. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings.

All six Aeronautics guides now cite FAA or NASA for flight forces,
aerodynamic coefficients, thrust, stability, pitot-static instruments,
and load-factor envelopes. Direct rendering verified inline citations,
bibliographies, and returns. Six source round trips and seven MDCROP
views passed with zero FLETCH findings.

All ten Agriculture guides now cite sources for mixed farming, soil health,
cropping calendars, crop water estimates, mechanization, nutrient planning,
Green Revolution wheat, aquaculture, and climate-smart agriculture.
Direct rendering verified inline citations and bibliography returns. Ten
source round trips and eleven MDCROP views passed with zero FLETCH findings.

## Full build after the wrapped-citation update

The fresh MkDocs build found inline citations in 801 of 2,485 guides.
The previous audit found 683. The 118 newly cited guides span Accounting,
Acoustics, Aeronautics, Agriculture, Algorithms, Animal Phylogeny,
Anthropology, Architecture, Architecture History, Artists and Architects,
Astrobiology, and Behavioral Economics. Every previously cited guide
retained citations. The refreshed source queue contains 1,684 guides.

The guide directory, MkDocs search index, and Explore entries cover the
same 2,485 guide routes across 242 modules. The comparison decoded
percent-encoded paths before matching. The Explore build produced 43,057
entries, including section anchors.

Pandoc 3.9 with citeproc produced identical citation and bibliography HTML
for an inline locator, a locator wrapped after the comma, and a locator
wrapped between the page abbreviation and number. The output retained the
page locator and bibliography target.

All nine Chromium tests passed against the fresh local site after staging
the Explore UI with the release build's template substitution. The tests
covered desktop and mobile guide navigation, keyboard citation and footnote
links, real WASM search under the project prefix, mobile search layout,
and recovery from a failed search index download. Public deployment and
independent claim review remain open.

## Cinema and Film

All eleven Cinema and Film guides now have citations covering early
exhibition, motion photography, continuity editing, Vitaphone,
Hollywood antitrust history, Italian neorealism, depth of field,
eyeline matching, release windows, and digital cinema packaging.
The overview now dates the surviving Muybridge horse sequence to 1878.
The silent-era guide describes the mix of dialogue, music, and sound
effects in The Jazz Singer using the Library of Congress essay.

Direct rendering verified 15 citation calls, bibliography targets, and
return links. All eleven source round trips and twelve MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Climate Science

All seven Climate Science guides now have inline citations for equilibrium
climate sensitivity, ocean acidification, CMIP6 experiment design,
radiative feedbacks, remaining carbon budgets, sea-level rise, and the
role of carbon dioxide removal in net-zero pathways. Direct Markdown
rendering verified the seven citation targets and returns. All seven
source round trips and eight MDCROP views passed with zero FLETCH findings.

A source scan against the last full-site inventory found 18 newly cited
guides across Cinema and Film and Climate Science. A fresh full-site
audit and independent claim review remain open.

## Compilers

All ten Compilers guides now cite the compiler driver stages, Flex
matching, GNU Bison parser tables, principal type inference, LLVM phi
semantics, backward liveness, instruction combining, linear-scan
allocation, instruction selection, or garbage-collection safepoints.
Direct rendering verified all ten citation targets and returns. Ten
source round trips and eleven MDCROP views passed, with zero FLETCH
findings. Independent claim review remains open.

## Codes

All ten Codes guides now cite sources for communication theory, Morse
timing, Unified English Braille, Chappe’s optical telegraph, maritime
signal flags, the international spelling alphabet, ASL fingerspelling,
rhythmic notation, perfect secrecy, and QR error correction. The Morse
guide now explains timed character boundaries. The QR guide identifies
codewords as the denominator for recovery percentages and removes the
guaranteed logo-area estimate. Direct rendering verified 13 citation
calls, bibliography targets, and return links. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Sitewide audit through Compilers

The full local build recorded 829 cited guides, up 28 across Cinema and
Film, Climate Science, and Compilers. All previously cited routes
retained citations. The directory and both search inventories match
all 2,485 routes across 242 modules. Explore generated 43,085 guide and
section entries. The rendered audit’s queue contains 1,656 uncited
guides. The ten Codes guides were verified separately by direct
rendering and will enter the sitewide total at the next build.

## Computer Architecture

All ten Computer Architecture guides now cite sources for Flynn’s taxonomy,
the ISA contract, x86 encoding, RISC-V load/store behavior, pipeline
forwarding, cache indexing, MOESI ownership, Tomasulo’s algorithm, CUDA
warps, and CXL device types. Direct rendering verified ten citation
targets and return links. Ten source round trips and eleven MDCROP views
passed with zero FLETCH findings. Independent claim review remains open.

## Computer Vision

All ten Computer Vision guides now cite sources for the vision pipeline,
planar camera calibration, SIFT, U-Net, HOG, Vision Transformers, epipolar
geometry, COCO average precision, bundle adjustment, and Tesseract OCR.
Direct rendering verified ten citation targets and return links.
Independent claim review remains open.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings.

## Cognitive Science

All ten Cognitive Science guides now cite sources for Marr’s levels,
inattentional blindness, feature integration, prospect theory, linguistic
effects on color discrimination, analogical transfer, delayed gratification,
the global neuronal workspace model, predictive coding, and learning
techniques. The cited language and development findings identify the task
or statistical controls that limit their interpretation. Direct rendering
verified ten citation targets and return links. Ten source round trips and
eleven MDCROP views passed with zero FLETCH findings. Independent claim
review remains open.

## Colors

All ten Colors guides now cite sources for colorimetry, blackbody spectra,
metamerism, standard-observer data and Munsell notation, color naming,
mauveine, additive mixing, WCAG contrast, structural color, and sRGB
encoding. Direct rendering verified eleven citation calls, bibliography
targets, and return links. Ten source round trips and eleven MDCROP views
passed with zero FLETCH findings. Independent claim review remains open.

The public homepage and Explore route returned HTTP 200 on the latest
check. The public Guides route still returned HTTP 404.

## Comics and Sequential Art

All ten guides now cite sources for sequential storytelling, the
Yellow Kid’s newspaper history, closure, panel reading order, Superman’s
debut, Wimmen’s Comix, the Pulitzer citation for Maus, manga serialization,
Will Eisner’s teaching, and the infinite canvas. Direct rendering
verified ten citation targets and return links. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Sitewide audit through Cognitive Science

The full local build verified 869 cited guides and 1,616 uncited guides.
The 40 newly cited guides span Codes, Computer Architecture, Computer
Vision, and Cognitive Science. All previously cited routes retained
citations. The directory, MkDocs search index, and Explore entries
match all 2,485 guide routes across 242 modules. Explore generated
43,125 guide and section entries. Colors and Comics and Sequential Art
added 20 guides after this checkpoint and passed direct rendering.

## Composite Materials

All ten Composite Materials guides now cite sources for load transfer,
rule-of-mixtures assumptions, fiber and matrix choice, laminate
coupling, automated fiber placement, aerospace structural
substantiation, the 787 airframe material mix, impact detectability,
and wind-blade end-of-service options. Direct rendering verified ten
citation targets and return links. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. Independent claim
review remains open.

## Coatings

All ten Coatings guides now cite sources for latex film formation,
prehistoric ochre processing, pigment volume concentration, wood stains,
varnish, galvanizing, adhesive bonding, sealant joints, stain-blocking
primers, and steel surface preparation. The surface-preparation guide
replaces an unsupported failure percentage with the documented effects of
contamination and surface profile on adhesion. Direct rendering verified
all ten citation links and returns. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. Independent claim review
remains open.

## Cloud Architecture

All ten Cloud Architecture guides now cite NIST or Microsoft documentation
for measured service, shared responsibility, Spot VM eviction, blob
archive rehydration, hub-and-spoke networking, messaging services,
Durable Functions replay, medallion architecture, budget alerts, and
Azure Arc. Direct rendering verified ten citation targets and returns.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Construction Materials

All ten Construction Materials guides now cite sources for whole-life
carbon accounting, historic adobe, Roman mortar, medieval timber
roof forms, Bessemer steelmaking, supplementary cementitious
materials, low-emittance glazing, cross-laminated timber, and
fiber-reinforced bridge strengthening. Direct rendering verified
all ten citation links and returns. Ten source round trips and
eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Control Theory

All ten Control Theory guides now cite sources for feedback, anti-windup,
reachability, linear quadratic regulation, Kalman filtering, the
small-gain theorem, Lyapunov stability, model predictive control,
model-reference adaptive control, and model-based reinforcement
learning. Direct rendering verified ten citation targets and returns.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Sitewide audit through Cloud Architecture

The full local build verified 919 cited guides and 1,566 uncited guides.
The 50 newly cited guides span Cloud Architecture, Coatings, Colors,
Comics and Sequential Art, and Composite Materials. Every previously
cited route retained citations. The directory and both search inventories
match all 2,485 guide routes across 242 modules. Explore generated 43,175
guide and section entries. Construction Materials and Control Theory were
verified separately by direct rendering after this checkpoint.

## Dynamical Systems

All ten Dynamical Systems guides now cite sources for local ODE
existence and uniqueness, phase lines, hyperbolic linearization,
Hopf bifurcation, the Poincaré–Bendixson theorem, period doubling,
Lorenz flow, contraction-generated fractals, period-three maps,
and oscillator synchronization. The cited statements give the
hypotheses where they affect application. Direct rendering verified
ten citation targets and returns. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. Independent claim
review remains open.

## Economic History

All ten Economic History guides now cite sources for historical GDP
estimates, written credit in Mesopotamia, double-entry bookkeeping,
the transatlantic slave trade, Britain’s industrialization, the
Federal Reserve Act, Depression-era banking panics, dollar–gold
convertibility, the oil embargo, and China’s WTO accession. The
new text identifies SlaveVoyages figures as reconstructed estimates
and the high-wage, cheap-energy account as Robert Allen’s argument.
Direct rendering verified ten citation targets and returns. Ten
source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Education

All ten Education guides now cite sources for learning context,
situated cognition, the zone of proximal development, retrieval
practice, Universal Design for Learning, formative assessment,
graduation-rate measurement, MOOC completion, school spending,
and Bloom’s tutoring comparison. The added text specifies the
cohorts or conditions behind the quantitative results. All ten
citation targets and returns rendered. After repairing two
misaligned connector rows in the curriculum diagram, ten source
round trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Digital Media

All ten Digital Media guides now cite sources for the attention
economy, reading patterns, feed ranking, content strategy,
accessible form errors, PageRank, dark patterns, data storytelling,
news diffusion, and ActivityPub. The new text dates the Facebook
ranking description and identifies the platform and period covered
by the Twitter study. Direct rendering verified ten citation links
and returns. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Sitewide audit through Education

The full local build verified 969 cited guides and 1,516 uncited guides.
The 50 newly cited guides span Construction Materials, Control Theory,
Dynamical Systems, Economic History, and Education. All previously cited
routes retained citations. The directory and both search indexes match
all 2,485 guide routes across 242 modules. Explore generated 43,225 guide
and section entries. Digital Media passed direct rendering after this
checkpoint.

## Economics

All five Economics guides now cite sources for opportunity cost,
adverse selection, Nash equilibrium, the revelation principle, and
expenditure-based GDP. The new text states the information assumptions
in Akerlof’s used-car model and the equilibrium qualification in
Myerson’s auction result. Direct rendering verified five citation
links and returns. Five source round trips and six MDCROP views
passed with zero FLETCH findings. Independent claim review remains open.

## Data Science

All seventeen Data Science guides now cite primary papers, textbooks,
or tool documentation. The new citations cover array strides, indexing,
preprocessing leakage, autograd, experiment tracking, data asset
versions, bias and variance, variational inference, entropy, convexity,
universal approximation, Bellman equations, interventions, differencing,
Vision Transformers, causal masking, and graph convolution. Direct
rendering verified seventeen citation links and returns. Seventeen
source round trips and eighteen MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Culinary History

All ten Culinary History guides now cite sources for early cooking
evidence, Babylonian recipes, medieval spice markets, the Columbian
Exchange, Escoffier, Appert, dashi, browning chemistry, and food spending.
The Wonderwerk Cave note distinguishes evidence of burning from evidence
about what the fire was used for. Direct rendering verified all ten
citation links and returns. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review remains
open.

## Dance

All ten Dance guides now cite sources for movement notation, the
French royal dance academy, Judson Dance Theater, flamenco, choreographic
motifs, Cunningham and Cage’s independent composition practices,
performance demands, the ballroom community, and motion capture in
BIPED. Direct rendering verified all ten citation links and returns.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Sitewide audit through Data Science

The full local build verified 1,001 cited guides and 1,484 uncited guides.
The 32 newly cited guides span Data Science, Digital Media, and Economics.
All previously cited routes retained citations. The directory and both
search indexes match all 2,485 guide routes across 242 modules. Explore
generated 43,257 guide and section entries. Culinary History and Dance
were verified separately by direct rendering after this checkpoint.

## Dyeing and Fiber

All ten guides now cite sources for colorfastness testing, indigo,
mordants, flax preparation, spindle spinning, plain weave, Indonesian
batik, mauveine, and textile design. Direct rendering verified all ten
citation links and returns. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review remains
open.

## Electrical Grid

All ten guides now cite EIA, DOE, FERC, or NERC sources for grid
architecture, generation, renewables, transmission, local distribution,
frequency response, pumped storage, virtual power plants, wholesale
markets, and black start restoration. Direct rendering verified all ten
citation links and returns. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review remains
open.

## Electronics

All ten guides now cite sources for sensor acquisition, circuit laws,
capacitors, filter specifications, MOSFET models, convolution, FIR
filters, image boundaries, CMOS inverters, and chip layout. Direct
rendering verified all ten citation links and returns. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Embedded Systems

All ten guides now cite sources for microcontroller integration, Cortex-M
exceptions, volatile ordering, interrupt latency, task scheduling, DMA
cache coherence, SPI, execution-time bounds, sleep states, and compiler
targets. Direct rendering verified all ten citation links and returns.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Energy Storage

All ten guides now cite sources for storage categories, the Nernst
equation, lithium-ion cathodes, solid electrolytes, vanadium flow
batteries, pumped hydro, compressed air, electrolysis, levelized cost,
and the ARPA-E DAYS program. Direct rendering verified all ten citation
links and returns. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Energy Systems

All eleven guides now cite sources for exergy analysis, photovoltaics,
wind turbines, pumped storage, electrolysis, ancillary services, AP1000
passive safety, stranded assets, the Rankine cycle, hydropower, and
economic dispatch. Direct rendering verified every citation link and
return. Eleven source round trips and twelve MDCROP views passed with
zero FLETCH findings. Independent claim review remains open.

## Engineers and Inventors

All ten guides now cite museum, archive, or institutional sources. The
additions document Vitruvius’s Renaissance reception, Watt’s condenser,
Faraday’s induction ring, Benz and Goodyear’s patents, the construction
of Babbage’s engine, the Morse–Vail demonstration, Goddard’s flight, and
the distinct contributions behind the point-contact and junction
transistors. All ten citation links and returns rendered correctly.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Environmental Engineering

All seven guides now cite sources for Clean Water Act permitting,
coagulation, secondary wastewater standards, criteria pollutants,
the waste hierarchy, CERCLA liability, and life cycle assessment.
All seven citation links and returns rendered correctly. Seven source
round trips and eight MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Sitewide audit through Environmental Engineering

The local MkDocs build and route comparison verified 1,099 cited
guides and 1,386 uncited guides. The 98 newly cited guides span ten
modules since the Data Science checkpoint. Every previously cited
route retained citations, and the uncited queue matches the rendered
audit. The guide directory, MkDocs search index, and Explore index
inputs cover the same 2,485 guide routes across 242 modules. Explore
generated 43,355 guide and section entries. The public homepage
returned HTTP 200 and the public Guides route returned HTTP 404.

## Ethics

All ten guides now cite sources for Hume’s is–ought distinction,
moral realism, Bentham, Kant, Aristotelian habituation, Rawls’s original
position, biomedical principlism, the Belmont Report, NIST AI governance,
and Rawls’s duty of assistance. Direct rendering verified every citation
link and return. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Explorers

All eleven guides now cite sources, from the Silk Roads and the
Magellan–Elcano expedition to Annapurna and stratospheric ballooning.
Sources document the contributions of Elcano, Sacagawea, Lachenal,
and Kipfer. Direct rendering verified each citation link and return.
Eleven source round trips and twelve MDCROP views passed with zero
FLETCH findings. Independent claim review remains open.

## Fashion

All eleven guides now cite sources for haute couture, Worth, Saint
Laurent’s ready-to-wear, Dior’s New Look, garment supply chains, fast
fashion, Rana Plaza, textile reuse and recycling, Simmel, digital garment
prototyping, and silhouette. Direct rendering verified all citation
links and returns. Eleven source round trips and twelve MDCROP views
passed with zero FLETCH findings. Independent claim review remains open.

## Criminology

All ten guides now cite sources for crime measurement, deterrence,
strain theory, social bonds, white-collar crime, organized crime,
policing outcomes, incarceration, and desistance. The policing guide
distinguishes evidence of short-term reductions from the limited
measurement of long-term outcomes. All citation links and returns
rendered correctly. Ten source round trips and eleven MDCROP views
passed with zero FLETCH findings. Independent claim review remains open.

## Development Studies

All ten guides now cite sources for UNDP indices, Truman’s Point Four,
Solow’s growth model, the capability approach, institutions, aid
effectiveness, microcredit evaluation, comparative advantage, Boserup,
and the Brundtland definition of sustainable development. All citation
links and returns rendered correctly. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. Independent claim review
remains open.

## Fluid Dynamics

All ten guides now cite sources for conservation laws, material
derivatives, Euler flow, viscosity, boundary layers, RANS models,
compressibility, lift, gravity waves, and finite differences. Direct
rendering verified every citation link and return. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Food Plants

All ten guides now cite sources for crop origins and diversity,
wheat ploidy, legume nitrogen fixation, Andean potatoes, wild apples,
brassicas, olives, sugarcane, Arabica coffee, and seed saving. All
citation links and returns rendered correctly. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Furniture

All ten guides now cite sources for flat-pack furniture, wood
movement, Egyptian furniture, Bauhaus, Eames, Danish chair design,
plywood, IKEA, workstation seating, and CNC simulation. Direct
rendering verified every citation link and return. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Geochemistry

All ten guides now cite sources for elemental classification, solar
abundances, radioactive decay, uranium–lead dating, oxygen isotopes,
the carbon cycle, hydrothermal vents, clay formation, seawater, and
meteorites. Direct rendering verified every citation link and return.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Historiography

All ten guides now cite sources for historical method, Herodotus,
Voltaire, Ranke, Bloch, Thompson, White, topic modeling, world-systems
analysis, and causal explanation. Direct rendering verified every
citation link and return. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Human–Computer Interaction

All twelve guides now cite sources for human-centred design, the
Memex, interaction gulfs, Fitts’ law, usability evaluation, controlled
experiments, card sorting, WCAG 2.2, groupware, human–AI interaction,
and professional ethics. All citation links and returns rendered
correctly. Twelve source round trips and thirteen MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Human Factors

All twelve guides now cite sources for operator performance,
scientific management, anthropometry, workload, human error, human
reliability analysis, flightcrew interfaces, automation, defense in
depth, crew resource management, self-report, and high reliability.
Every citation and return link rendered correctly. Twelve source round
trips and thirteen MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## HVAC

All ten guides now cite sources for system layouts, coefficients of
performance, vapor compression, refrigerants, boiler distribution,
heat pumps, ventilation, duct leakage, controls, and efficiency
ratings. All citation and return links rendered correctly. Ten source
round trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Formal Methods

All seven guides now cite sources for specification and verification,
propositional satisfiability, Kripke structures, LCF proof kernels,
type soundness, TLA+, and abstract interpretation. Every citation and
return link rendered correctly. Seven source round trips and eight
MDCROP views passed with zero FLETCH findings. Independent claim review
remains open.

## Geotechnical Engineering

All ten guides now cite sources for site investigation, soil
classification, effective stress, consolidation, shear strength, slope
stability, shallow and deep foundations, retaining structures, and
ground improvement. Every citation and return link rendered correctly.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Freshwater Biology

All ten guides now cite sources for aquatic surveys, stratification,
the river continuum, wetland classification, biological indicators,
nutrient limitation, trophic state, whole-lake experiments, invasive
mussels, and dissolved oxygen. All citation and return links rendered
correctly. Ten source round trips and eleven MDCROP views passed with
zero FLETCH findings. Independent claim review remains open.

## Coral Reefs

All ten guides now cite sources for reef structure and formation,
coral skeletons, symbiosis, herbivory, bleaching, Coral Triangle
diversity, acidification, runoff, and restoration. Direct rendering
verified every citation and return link. Ten source round trips and
eleven MDCROP views passed with zero FLETCH findings. Independent claim
review remains open.

## Horticulture

All ten guides now cite sources for horticultural crops, propagation,
grafting, ornamental micropropagation, soil texture, irrigation,
integrated pest management, pruning, controlled environments, and
landscape site analysis. Every citation and return link rendered
correctly. Ten source round trips and eleven MDCROP views passed with
zero FLETCH findings. Independent claim review remains open.

## Chemists and Naturalists

All ten guides now cite sources for periodic classification, Linnaean
naming, oxygen and combustion, Dalton’s atomic theory, Wöhler’s urea,
van ’t Hoff’s work on osmotic pressure, natural selection, the
Humboldt–Bonpland expedition, and industrial polymers. Every citation
and return link rendered correctly. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. Independent claim review
remains open.

## Chemical Engineering

All six guides now cite sources for material and energy balances,
thermodynamic relations, reaction rate and residence time, molecular
transport, vapor–liquid equilibrium, and process safety documentation.
Every citation and return link rendered correctly. Six source round
trips and seven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Entomology

All ten guides now cite sources for insect anatomy, cuticle structure,
wing classification, metamorphosis, inclusive fitness, insect–plant
coevolution, pollination, diapause, integrated pest management, and
forensic interval estimation. Every citation and return link rendered
correctly. Ten source round trips and eleven MDCROP views passed with
zero FLETCH findings. Independent claim review remains open.

## Fermentation and Spirits

All ten guides now cite sources for alcoholic fermentation, malting,
terroir, vapor–liquid equilibrium, Scotch whisky, Cognac, vodka, rum,
sake, and punch culture. Direct rendering verified every citation and
return link. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Finance

All five guides now cite sources for asset allocation, portfolio
covariance, options, fixed-rate bond pricing, and market risk measures.
Direct rendering verified every citation and return link. Five source
round trips and six MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Human Biology

All eleven guides now cite OpenStax anatomy and physiology chapters
for levels of organization, skeletal muscle, circulation, gas
exchange, nervous tissue, hormones, immunity, digestion, renal
reabsorption, gametes, and skin. Direct rendering verified every
citation and return link. Eleven source round trips and twelve MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Developmental Biology

All ten guides now cite sources for cleavage, gastrulation, inductive
signaling, Hox genes, organogenesis, neurulation, stem-cell properties,
pluripotency, and axolotl regeneration. Direct rendering verified every
citation and return link. Ten source round trips and eleven MDCROP views
passed with zero FLETCH findings. Independent claim review remains open.

## Biophysics

All ten guides now cite sources for physical approaches to biology,
ATP coupling, protein folding, structural methods, membranes, the
Hodgkin–Huxley model, molecular motors, single-molecule measurements,
gene-expression variability, and interpretation of predicted structures.
Every citation and return link rendered correctly. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Biochemistry

All ten guides now cite OpenStax sections for biomolecules, buffering,
protein structure, enzyme catalysis, ATP coupling, glycolysis, pyruvate
oxidation, lipid metabolism, photosynthesis, and cell signaling.
Direct rendering verified every citation and return link. Ten source
round trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Biomedical Engineering

All nine guides now cite sources for device classification, trabecular
bone mechanics, implant metals, MRI, biosensors, neural recordings,
amputation rehabilitation, 510(k) review, and tissue scaffolds. Direct
rendering verified every citation and return link. Nine source round
trips and ten MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Sitewide audit through Biomedical Engineering

The local MkDocs build verified 1,373 cited guides and 1,112 uncited
guides. The 274 newly cited guides span 28 modules since the Environmental
Engineering checkpoint. All previously cited routes retained their
citations. The directory, MkDocs search index, and Explore index inputs
cover the same 2,485 guide routes across 242 modules. Explore generated
43,629 guide and section entries. The public homepage returned HTTP 200
and the public Guides directory returned HTTP 404.

## Information Theory

All ten guides now cite sources for entropy, prefix codes, channel
capacity, cross-entropy, rate–distortion, multiple access, Kolmogorov
complexity, quantum entropy, and the Fisher metric. Direct rendering
verified every citation and return link. Ten source round trips and
eleven MDCROP views passed with zero FLETCH findings. Independent claim
review remains open.

## Industrial Design

All ten guides now cite sources for the scope of industrial design,
Arts and Crafts, Braun, the Double Diamond, materials selection,
anthropometry, interaction design, ecodesign, parametric modeling,
and Sullivan’s discussion of form and function. Direct rendering
verified every citation and return link. Ten source round trips and
eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Infrastructure Systems

All ten guides now cite sources for sector interdependence, critical
infrastructure classification, resilience, bridge deterioration, asset
management, digital twins, local sea-level scenarios, operational
technology security, and life-cycle procurement. Direct rendering
verified every citation and return link. Ten source round trips and
eleven MDCROP views passed with zero FLETCH findings. Independent claim
review remains open.

## Intellectual History

All ten guides now cite sources for contextual interpretation, Marx,
Kuhn, the Enlightenment, Darwin and Wallace, the Vienna Circle,
Saussure, scientific revolutions, and global intellectual history.
Every citation and return link rendered correctly. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## International Relations

All ten guides now have claim-level citations. Direct rendering verified
every citation and return link. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review remains
open.

## Journalism

All ten guides now have claim-level citations. The sources cover
verification, Venetian newsletters, beat reporting, the inverted pyramid,
objectivity, investigative records, the First Amendment, Cartier-Bresson,
broadcast writing, and online news discovery. Direct rendering verified
every citation and return link. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review remains
open.

## Jewelry

All eleven guides now have claim-level citations spanning gem
identification, precious metals, crystallography, optical cut quality,
casting, settings, hallmarks, Egyptian jewelry, pearls, lab-grown
diamonds, and trade roles. Direct rendering verified every citation and
return link. Eleven source round trips and twelve MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Fresh corpus checkpoint

A fresh local MkDocs build verified 1,444 cited guides and 1,041 guides
awaiting their first inline citation. All 2,485 frozen routes were
reachable through the directory and had page entries in both the MkDocs
index and the generated WASM search input. The route inventory matched
the baseline, and every guide cited in the baseline still rendered
citations. The audit emitted a refreshed source queue and checked all
rendered citation and return links. Public deployment and independent
claim review remain open.

## Programming Languages

All eighteen guides now have claim-level citations to language
specifications, project documentation, or a primary history. The
cheat sheet's language jump links now resolve to their rendered
headings, including separate targets for C and C++. Direct rendering
verified the citation, return, and cheat-sheet links. Eighteen source
round trips and nineteen MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Law

All eight guides now have claim-level citations covering constitutional
authority, the model UCC, U.S. patents, EU data protection, federal
antitrust, Delaware corporate governance, Title VII, and treaty
obligations. Direct rendering verified the citation and return links.
Eight source round trips and nine MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Library and Information Science

All ten guides now have claim-level citations. The sources cover
Ranganathan, Dewey, MARC 21, LCSH, subject indexing, inverted indexes,
digital preservation, collection maintenance, DOIs, and information
literacy. Direct rendering verified citation and return links. Ten
source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Leatherworking

All ten guides now have claim-level citations. The care guide
distinguishes care of working goods from conservation of museum
objects. Direct rendering verified citation and return links. Ten
source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Lie Groups

All ten guides now have claim-level citations. The root systems guide
uses trace-zero diagonal matrices for its sl(n, C) Cartan example.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Literature

All ten guides now have claim-level citations covering genre, narrative
order, oral formulae, dramatic plot, the novel, meter, rasa, New
Criticism, translation, and canon formation. Direct rendering verified
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Machine Learning Theory

All ten guides now have claim-level citations spanning PAC learning,
VC dimension, Rademacher complexity, bias and variance, kernels, neural
tangent limits, double descent, and generalization. Direct rendering
verified citation and return links. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. Independent claim review
remains open.

## Manufacturing

All ten guides now have claim-level citations covering process
families, GD&T, turning, CNC coordinates, extrusion, sand casting,
fusion welding, the Toyota Production System, control charts, and
digital twins. Direct rendering verified citation and return links.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Marine Biology

All ten guides now have claim-level citations. The marine ecology
guide presents the 10% rule as a rough approximation and explains
that transfer efficiency varies across ecosystems. Direct rendering
verified all citation and return links. Ten source round trips and
eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Marketing

All ten guides now have claim-level citations covering the marketing
concept, buyer behavior, segmentation, brand equity, product levels,
promotion, channel functions, research methods, search visibility, and
customer acquisition cost. Direct rendering verified all citation and
return links. Ten source round trips and eleven MDCROP views passed with
zero FLETCH findings. Independent claim review remains open.

## Materials

All ten guides now have claim-level citations covering material
selection, crystal lattices, bonding, semiconductors, the phase rule,
polymer architecture, quantum dots, fractography, thermal diffusivity,
and density functional theory. Direct rendering verified all citation
and return links. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Materials Processing

All ten guides now have claim-level citations spanning microstructure,
phase transformations, annealing, solidification, dislocations,
fracture mechanics, vapor deposition, sintering, polymer rheology,
and metallography. Direct rendering verified all citation and return
links. Ten source round trips and eleven MDCROP views passed with zero
FLETCH findings. Independent claim review remains open.

## Mathematicians and Logicians

All ten guides now have claim-level citations. The sources support
historical attributions and mathematical context from Euclid's
Elements through Turing's work on the decision problem. Direct
rendering verified citation and return links. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Media Studies

All ten guides now have claim-level citations on media theory,
ownership and pluralism, platform economics, journalism, audiences,
recommendation systems, and global media. Direct rendering verified
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Mineralogy

All ten guides now have claim-level citations on classification,
bonding, crystal symmetry, silicate structures, oxides, carbonates,
hardness, gem grading, ore formation, and specimen identification.
Direct rendering verified all citation and return links. Ten source
round trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Music Theory

All ten guides now have claim-level citations across acoustics,
tuning, modes, meter, triads, voice leading, modulation, form,
orchestration, and post-tonal analysis. Direct rendering verified all
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Mythology

All twelve guides now have claim-level citations to primary texts,
scholarship, and cultural institutions. The Slavic guide identifies
the Perun–Veles account as a scholarly reconstruction. Direct
rendering verified citation and return links. Twelve source round
trips and thirteen MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Metalworking

All ten guides now have claim-level citations on metals, extraction,
casting, forging, rolling, machining, welding, heat treatment,
electroplating, and dimensional tolerances. Direct rendering verified
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Masonry

All ten guides now have claim-level citations. The mortar guide
identifies the four mortar types covered by ASTM C270 and clarifies
its laboratory property specification. The overview describes
masonry's limited tensile capacity. Direct rendering verified all
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Natural Sciences

All nineteen guides now have claim-level citations, from measurement
scales, chemistry, and cell biology to geophysics, climate, plasma
physics, organic chemistry, and ecology. Direct rendering verified
citation and return links. Nineteen source round trips and twenty
MDCROP views passed with zero FLETCH findings. Independent claim review
remains open.

## Naval Architecture

All ten guides now have claim-level citations spanning buoyancy,
hull geometry, propulsion, hull-girder bending, seakeeping, emergency
power, block construction, bulk carriers, and offshore foundations.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Networking

All ten guides now have claim-level citations, primarily to RFCs.
Reformatted several ASCII diagrams as tables, lists, or prose after
PROOF flagged their box layouts. Direct rendering verified all
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Neuroscience

All five guides now have claim-level citations covering cerebellar
function, membrane equilibrium, the visual pathway, Hopfield
networks, and the Hodgkin–Huxley model. Direct rendering verified
citation and return links. Five source round trips and six MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Nutrition

All ten guides now have claim-level citations. The dietary patterns
guide cites the revised PREDIMED analysis and describes the effect
estimate as a difference in hazard in the study population. Direct
rendering verified all citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Operations Research

All ten guides now have claim-level citations spanning optimization,
duality, network flow, queues, scheduling, simulation, and dynamic
programming. Reworked several diagrams and repaired a scheduling table
header after PROOF flagged their formatting. Direct rendering verified
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Oral Tradition

All ten guides now have claim-level citations spanning composition
in performance, Homeric formulae, mnemonic techniques, epic,
folklore, transmission, oral history, and archival recording.
Direct rendering verified citation and return links. Ten source
round trips and eleven MDCROP views passed with zero FLETCH
findings. Independent claim review remains open.

## Organizational Behavior

All seven guides now have claim-level citations covering motivation,
leadership, work groups, organizational design, industry strategy,
and change. Direct rendering verified all citation and return links.
Seven source round trips and eight MDCROP views passed with zero
FLETCH findings. Independent claim review remains open.

## Operating Systems

All eight guides now have claim-level citations to platform
documentation or standards. Direct rendering verified all citation
and return links. Eight source round trips and nine MDCROP views
passed with zero FLETCH findings. Independent claim review remains
open.

## Paleontology

All eleven guides now have claim-level citations on the fossil record,
stratigraphy, preservation, deep time, extinction, evolution, and
paleoclimate proxies. The Precambrian guide gives the Hadean boundaries
from the December 2024 international chart. Direct rendering verified
citation and return links. Eleven source round trips and twelve MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Partial Differential Equations

All ten guides now have claim-level citations on classification,
characteristics, the wave and heat equations, harmonic functions,
Sturm–Liouville theory, distributions, Sobolev spaces, and finite
differences. Direct rendering verified citation and return links.
Ten source round trips and eleven MDCROP views passed with zero
FLETCH findings. Independent claim review remains open.

## Planetary Science

All ten guides now have claim-level citations on Solar System
formation, planetary structure and atmospheres, Martian geology,
small bodies, exoplanets, habitability, and planetary seismology.
Direct rendering verified all citation and return links. Ten source
round trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Philosophy of Science

All ten guides now have claim-level citations spanning scientific
method, logical empiricism, falsification, paradigms, research
programmes, underdetermination, realism, explanation, the strong
programme, and quantum measurement. Direct rendering verified all
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Philosophy of Mind

All ten guides now have claim-level citations on dualism,
functionalism, consciousness, the Chinese Room, qualia, free will,
eliminative materialism, embodied cognition, and the Turing test.
Direct rendering verified citation and return links. Ten source
round trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Philosophy of Language

All ten guides now have claim-level citations on meaning and reference,
descriptions, Wittgenstein, speech acts, modal semantics, compositionality,
implicature, and lambda abstraction. Direct rendering verified citation
and return links. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Philosophy

All seven overview guides now have claim-level citations on
philosophical methods, logic, epistemology, metaphysics, philosophy
of mind, ethics, and scientific method. Direct rendering verified
citation and return links. Seven source round trips and eight MDCROP
views passed with zero FLETCH findings. Independent claim review
remains open.

## Programming Language Theory

All ten guides now have claim-level citations on semantics, lambda
calculus, type safety, domain theory, propositions as types, dependent
types, effects, verified compilers, and gradual typing. Direct
rendering verified citation and return links. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Periodic Table

All twelve guides now have claim-level citations on periodic law,
isotopes, discovery, valence, bonding, element classification, and
periodic trends. Direct rendering verified citation and return
links. Twelve source round trips and thirteen MDCROP views passed
with zero FLETCH findings. Independent claim review remains open.

## Pigments

All eleven guides now have claim-level citations spanning pigment and
dye chemistry, archaeological finds, art materials, and light damage.
The Blombos section describes evidence of ochre processing and
acknowledges that the mixture's intended use is uncertain. The Tyrian
purple section describes it as a luxury colorant. Direct rendering
verified citation and return links. Eleven source round trips and
twelve MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Plastics and Polymers

All ten guides now have claim-level citations spanning
polymerization, thermoplastics, thermosets, elastomers, processing,
additives, degradation, compostability, and PEEK. Direct rendering
verified citation and return links. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. Independent claim review
remains open.

## Printing and Publishing

All ten guides now have claim-level citations covering clay tablets,
papermaking, East Asian and European movable type, incunabula,
newsletters, industrial presses, trade regulation, and PostScript.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Political Science

All seven guides now have claim-level citations on levels of analysis,
realism, humanitarian consequences, the history of geopolitics,
electoral systems, Security Council voting, and comparative advantage.
Direct rendering verified citation and return links. Seven source
round trips and eight MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Political Reformers

All eleven guides now have claim-level citations on historical
reforms and the volume's organizing framework. The witness guide
also clarifies the description of Turing's work on decidability.
Direct rendering verified citation and return links. Eleven source
round trips and twelve MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Political History

All ten guides now have claim-level citations on institutional
change, revolution, imperialism, the July Crisis, decolonization,
Cold War historiography, Bretton Woods, democratic erosion,
competitive authoritarianism, and historical evidence. Direct
rendering verified citation and return links. Ten source round trips
and eleven MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Psychology

All seven guides now have claim-level citations. The organizational
guide identifies its older selection-validity estimates as historical
and cites the revised meta-analysis on range restriction. Direct
rendering verified citation and return links. Seven source round trips
and eight MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Query Languages

All thirteen numbered guides now have claim-level citations.
Documentation and specifications cover relational queries, SQL
dialects, analytics engines, Kusto, document and key-value stores,
and GraphQL. Direct rendering verified citation and return links.
Thirteen source round trips and fourteen MDCROP views passed with
zero FLETCH findings. Independent claim review remains open.

## Radio and Television

All ten guides now have claim-level citations spanning spectrum
management, propagation, electromagnetic theory, radio licensing,
network broadcasting, mechanical television, cable, spectrum
auctions, and early streaming. Direct rendering verified citation
and return links. Ten source round trips and eleven MDCROP views
passed with zero FLETCH findings. Independent claim review remains
open.

## Reinforcement Learning

All ten guides now have claim-level citations on MDPs, policy
evaluation, Monte Carlo prediction, Q-learning, value approximation,
policy gradients, PPO, Dyna, and offline learning. Direct rendering
verified citation and return links. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. Independent claim
review remains open.

## Religious Studies

All eight guides now have claim-level citations on theories of
religion, religious traditions, natural theology, sociology of
religion, and the history of science and religion. Direct rendering
verified citation and return links. Eight source round trips and
nine MDCROP views passed with zero FLETCH findings. Independent
claim review remains open.

## Current worktree citation checkpoint

Direct Markdown rendering of the current worktree found inline citations
on 1,926 of the 2,485 baseline guides. All cited guides had matching
reference and return anchors. This count supersedes the running total.
The refreshed backfill queue contains 559 guides across 58 modules.
Computing (29), Historical Geography (18), and World Languages (15)
have the largest remaining queues. Site deployment and independent
claim review remain open.

## Remote Sensing

All ten guides now have inline citations for introductory claims on
spectral bands, passive and active instruments, lidar, satellite orbits,
image correction, interferometry, and Earth observation applications.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Rhetoric

All ten guides now cite introductory claims about classical rhetoric,
argumentation, rhetorical figures, digital rhetoric, and composition.
Direct rendering verified reference and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
Independent claim review remains open.

## Robotics

All ten guides now cite introductory claims about navigation, kinematics,
dynamics, sensing, localization and mapping, planning, control, actuation,
ROS 2, and imitation learning. Direct rendering verified citation and return
links. Ten source round trips and eleven MDCROP views passed with zero
FLETCH findings. The running coverage count is 1,956 of 2,485 numbered
guides, with 529 awaiting a first citation. Independent claim review and
public directory verification remain open.

## Semiotics

All ten guides now have inline citations for introductory claims about
sign theory, structuralism, myth, deconstruction, narrative, visual
communication, cultural semiotics, and architecture. Direct rendering
verified citation and return links. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. The running count is
1,966 of 2,485 guides, with 519 awaiting their first inline citation.

## Social History

All ten guides now cite introductory claims on social history, the Annales
School, the longue durée, labor history, cliometrics, gender history,
subaltern historiography, material culture, collective memory, and digital
history. Direct rendering verified citation and return links. Ten source
round trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 1,976 of 2,485 guides, with 509 awaiting a first citation.

## Sociology

All ten guides now cite introductory claims about social structure,
stratification, organizations, movements, deviance, households, religion,
digital access, and research methods. Direct rendering verified citation
and return links. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. The running count is 1,986 of 2,485 guides,
with 499 awaiting a first inline citation.

## Signal Processing

All ten guides now cite introductory claims on frequency response,
Fourier analysis, sampling, filter types, convolution, the z-transform,
stationarity, spectral estimation, wavelets, and sample-rate conversion.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. A fresh direct render across the frozen 2,485-guide inventory
found 1,998 guides with inline citations and matching reference and
return links. This supersedes the running count and leaves 487 guides
awaiting their first citation. Computing, Historical Geography, and
World Languages remain the largest queues.

## Computing

All 29 guides now cite introductory claims about software tooling, web
architecture, infrastructure, testing, computing theory, networking,
defensive security, algorithms, and distributed systems. Direct rendering
verified citation and return links. The computing-software source custody
checks passed 29 round trips and 30 MDCROP views with zero FLETCH findings.
The running count is 2,027 of 2,485 guides with citations, leaving 458
awaiting their first citation. Historical Geography is the largest remaining
queue from the last corpus audit.

## Historical Geography

All 18 guides now have inline references for introductory claims, from
medieval landholding and political titles to regional dynasties, trade
routes, and empires. Direct rendering verified citation and return links.
Eighteen source round trips and nineteen MDCROP views passed with zero
FLETCH findings. The running count is 2,045 of 2,485 guides, with 440
awaiting a first citation.

## World Languages

All 15 guides now cite introductory claims on language families, phrase
usage, linguistic history, writing systems, register, and tone. Direct
rendering verified citation and return links. Fifteen source round trips
and sixteen MDCROP views passed with zero FLETCH findings. The running
count is 2,060 of 2,485 guides, with 425 awaiting a first citation.

## Textiles

All 14 guides now have inline citations for introductory claims on fibers,
spinning, fabric structure, dyeing, trade, leather, patternmaking, sewing,
technical fabrics, and the fashion industry. Direct rendering verified
citation and return links. Fourteen source round trips and fifteen MDCROP
views passed with zero FLETCH findings. The running count is 2,074 of
2,485 guides, with 411 awaiting their first citation.

## Read This First

All 13 guides now have inline citations and direct rendering verified
reference and return links. The food and warnings guides now direct
readers to identify wild plants and mushrooms before eating and remove
the instruction to induce vomiting. Thirteen source round trips passed.
The full source validation stopped at Proof diagram-width errors in the
food, tools, and machines guides. Source artifacts were regenerated and
the downstream validation remains open. The running count is 2,087 of
2,485 guides with inline citations, leaving 398 awaiting their first.

The follow-up corrected diagram widths in Food, Tools, and Machines.
The full source validation then passed: 13 round trips, 14 MDCROP views,
and zero FLETCH findings. Proof issued structural warnings under the
shared configuration and returned success.

## Pathology

All 12 guides now cite introductory claims about tissue injury, repair,
shock, immune injury, cancer, inherited conditions, toxic exposure,
specimen processing, reporting, and laboratory quality. Direct rendering
verified citation and return links. Twelve source round trips and
thirteen MDCROP views passed with zero FLETCH findings. The running count
is 2,099 of 2,485 guides, with 386 awaiting their first citation.

## Clinical Medicine

All 12 guides now cite introductory claims on diagnosis, clinical
encounters, diagnostic tests, evidence appraisal, chronic care,
multimorbidity, handoffs, referrals, screening, capacity, and safety.
Direct rendering verified citation and return links. Twelve source
round trips and thirteen MDCROP views passed with zero FLETCH findings.
The running count is 2,111 of 2,485 guides, with 374 awaiting a first citation.

## Disease

All 11 guides now cite introductory claims about categories of disease,
clinical examples, genetics, and epidemiology. Direct rendering verified
citation and return links. Eleven source round trips and twelve MDCROP
views passed with zero FLETCH findings. The running count is 2,122 of
2,485 guides, with 363 awaiting their first citation.

## Spices

All 11 guides now cite introductory claims about spice trade, the parts
of plants used as spices, and the sensory chemistry of capsaicin.
Direct rendering verified citation and return links. Eleven source
round trips and twelve MDCROP views passed with zero FLETCH findings.
The running count is 2,133 of 2,485 guides, with 352 awaiting a first citation.

## Sports Science

All 11 guides now cite introductory claims about exercise physiology,
aerobic capacity, strength, biomechanics, training, nutrition, antidoping
rules, motivation, rehabilitation, and performance monitoring. Direct
rendering verified citation and return links. Eleven source round trips
and twelve MDCROP views passed with zero FLETCH findings. The running
count is 2,144 of 2,485 guides, with 341 awaiting a first citation.

## Telecommunications

All 11 guides now cite introductory claims on communication models,
spectrum, modulation, broadcasting, cellular networks, satellites,
fiber optics, backbone routing, wireless standards, coding, and radio
interference. Direct rendering verified citation and return links.
Eleven source round trips and twelve MDCROP views passed with zero
FLETCH findings. The running count is 2,155 of 2,485 guides, with 330
awaiting a first citation.

## Public Health

All 11 guides now cite introductory claims on public health services,
epidemiology, surveillance, infection prevention, immunization, chronic
disease, sanitation, health coverage, policy, emergency communication,
and burden measurement. Direct rendering verified citation and return
links. Eleven source round trips and twelve MDCROP views passed with zero
FLETCH findings. The running count is 2,166 of 2,485 guides, with 319
awaiting a first citation.

## Nanotechnology

All 11 guides now cite claims on nanoscale properties, fabrication,
microsensors, nanomaterials, graphene, polymer self-assembly, electronics,
medical imaging research, and applications. The Operator's Frame citation
appears in its nanotechnology section. Direct rendering verified citation
and return links. Eleven source round trips and twelve MDCROP views passed
with zero FLETCH findings. The running count is 2,177 of 2,485 guides, with
308 awaiting a first citation.

## Medicine

All 11 guides now cite introductory claims about pharmacokinetics,
antibiotics, vaccination, therapeutic drug classes, anesthesia, and
medical imaging. Direct rendering verified citation and return links.
Eleven source round trips and twelve MDCROP views passed with zero
FLETCH findings. The running count is 2,188 of 2,485 guides, with 297
awaiting a first citation.

## Quantum Computing

All ten guides now cite introductory claims about circuits, measurement,
algorithms, error correction, fault tolerance, variational methods,
communication, noisy devices, transpilation, and machine learning.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 2,198 of 2,485 guides, with 287 awaiting a first citation.

## Space Exploration

All ten guides now cite claims on mission history, orbital principles,
electric propulsion, launch and reuse history, spacecraft thermal
control, planetary flybys, human physiology, commercial space, and
exploration objectives. Direct rendering verified citation and return
links. Ten source round trips and eleven MDCROP views passed with zero
FLETCH findings. The running count is 2,208 of 2,485 guides, with 277
awaiting their first citation.

## Statistical Mechanics

All ten guides now cite introductory claims about microscopic states,
Boltzmann weights, ensembles, quantum statistics, critical phenomena,
renormalization, the Ising model, nonequilibrium work, and entropy.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 2,218 of 2,485 guides, with 267 awaiting a first citation.

## Systems Engineering

All ten guides now cite claims about the engineering lifecycle,
requirements, trade studies, verification and validation, SysML,
reliability analysis, interfaces, model-based engineering, and the
Mars Climate Orbiter mishap. Direct rendering verified citation and
return links. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. The running count is 2,228 of 2,485 guides,
with 257 awaiting a first citation.

## Social Reformers

All ten guides now cite introductory historical or biographical claims.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 2,238 of 2,485 guides, with 247 awaiting a first citation.

## Rope and Cordage

All ten guides now cite introductory claims about fiber, twist, braid,
creep, knots, historical cordage, rigging, sling labeling, and modern
synthetic rope. Direct rendering verified citation and return links.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. The running count is 2,248 of 2,485 guides, with 237 awaiting
their first citation.

## Plumbing

All ten guides now cite introductory claims about water distribution,
history, pipe materials, joints, backflow, venting, fixtures, lead,
recirculation, and code adoption. Direct rendering verified citation and
return links. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. The running count is 2,258 of 2,485 guides,
with 227 awaiting their first citation.

## Philosophers and Thinkers

All ten guides now cite introductory claims spanning ancient and
medieval thought, early modern epistemology, idealism, historical
materialism, logic, and twentieth-century political philosophy.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 2,268 of 2,485 guides, with 217 awaiting a first citation.

## Pharmacology

All ten guides now cite introductory claims about drug exposure,
receptor binding, concentration-response relationships, metabolism,
drug classes, cancer biomarkers, development, and pharmacogenomics.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 2,278 of 2,485 guides, with 207 awaiting a first citation.

## Mycology

All ten guides now cite introductory claims about fungal biology,
taxonomy, ecology, edible species, poisoning, psilocybin research,
plant and animal health, and fermentation. Direct rendering verified
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. The running count is 2,288 of
2,485 guides, with 197 awaiting a first citation.

## Immunology

All ten guides now cite introductory claims about innate and adaptive
immunity, immune cells, cytokines, vaccination, cancer immunotherapy,
autoimmunity, and immunodeficiency. Direct rendering verified citation
and return links. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. The running count is 2,298 of 2,485 guides,
with 187 awaiting a first citation.

## Microbiology

All ten guides now cite introductory claims about classification, cell
structure, clinical examples, microbiomes, nutrient cycles, colonization,
antimicrobial resistance, gene expression, and food fermentation.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 2,308 of 2,485 guides, with 177 awaiting a first citation.

## Security Engineering

All 11 guides now cite introductory claims on defensive engineering,
secure design, patch management, identity, incident response, exercises,
compliance, and zero trust. Eleven source round trips and twelve MDCROP
views passed with zero FLETCH findings. A fresh direct render across the
frozen 2,485-guide inventory found 2,317 guides with inline citations
and matching reference and return links. This supersedes the running
count and leaves 168 guides awaiting their first citation across 24 modules.

## Military History

All 11 guides now cite historical claims about institutions, logistics,
chronology, diplomacy, and the public record of NATO's 2016 Warsaw
Summit. Direct rendering verified citation and return links. Eleven
source round trips and twelve MDCROP views passed with zero FLETCH
findings. The running count is 2,328 of 2,485 guides, with 157 awaiting
their first citation.

## Scripting

All ten guides now cite introductory claims about shell pipelines,
Windows Batch, PowerShell, Bash, Zsh, fish, awk, sed, and Perl.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 2,338 of 2,485 guides, with 147 awaiting a first citation.

## Theater and Performance

All ten guides now cite introductory claims on performance archives,
Greek theater, medieval drama, Shakespeare, Ibsen, acting theory, stage
lighting, opera, modern dance, and performance studies. Direct rendering
verified citation and return links. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. The running count is
2,348 of 2,485 guides, with 137 awaiting a first citation.

## Translation

All ten guides now cite introductory claims about linguistic equivalence,
translation history, Bible and literary translation, Nabokov, grammatical
differences, interpreting, neural machine translation, and BLEU.
Direct rendering verified citation and return links. Ten source round
trips and eleven MDCROP views passed with zero FLETCH findings.
The running count is 2,358 of 2,485 guides, with 127 awaiting a first citation.

## Watchmaking

All ten guides now cite introductory claims about early timekeeping,
escapements, pendulum clocks, Harrison's H4, wristwatches, quartz,
atomic time, and movement anatomy. Direct rendering verified citation
and return links. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. The running count is 2,368 of 2,485 guides,
with 117 awaiting a first citation.

## Woodworking

All ten guides now cite introductory claims about wood movement,
species, hand tools, machine guarding, joinery, sanding, finishing,
furniture construction, turning, and dust control. Direct rendering
verified citation and return links. Ten source round trips and eleven
MDCROP views passed with zero FLETCH findings. The running count is
2,378 of 2,485 guides, with 107 awaiting a first citation.

## Writers and Poets

All ten guides now cite introductory literary, biographical, or
publication-history claims. Direct rendering verified citation and
return links. Ten source round trips and eleven MDCROP views passed
with zero FLETCH findings. The running count is 2,388 of 2,485 guides,
with 97 awaiting a first citation.

## Zoology

All ten guides now cite introductory claims on animal diversity, body
plans, physiology, behavior, evolution, development, trophic levels,
and conservation. Direct rendering verified citation and return links.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. The running count is 2,398 of 2,485 guides, with 87 awaiting
their first citation.

## Veterinary Medicine

All ten guides now cite introductory claims about veterinary roles,
comparative anatomy and physiology, infection prevention, One Health,
preventive care, herd health, reptile husbandry, anesthesia, and food
inspection. Direct rendering verified citation and return links. Ten
source round trips and eleven MDCROP views passed with zero FLETCH
findings. The running count is 2,408 of 2,485 guides, with 77 awaiting
their first citation.

## Visionaries

All ten guides now cite introductory claims about publications, reform
projects, scientific ideas, systems thinking, human-computer interaction,
and space exploration. Direct rendering verified citation and return
links. Ten source round trips and eleven MDCROP views passed with zero
FLETCH findings. The running count is 2,418 of 2,485 guides, with 67
awaiting their first citation.

## Transportation

All nine guides now cite introductory claims on modal systems, rail,
road design, maritime safety, airports, intermodal freight, transit,
driver assistance, and transportation economics. Direct rendering
verified citation and return links. Nine source round trips and ten
MDCROP views passed with zero FLETCH findings. The running count is
2,427 of 2,485 guides, with 58 awaiting a first citation.

## Sports History

All nine guides now cite historical claims about ancient and modern sport,
tournaments, codification, basketball, judo, Formula 1, and broadcasting.
Direct rendering verified citation and return links. Nine source round
trips and ten MDCROP views passed with zero FLETCH findings.
The running count is 2,436 of 2,485 guides, with 49 awaiting a first citation.

## Urban Planning

All seven guides now cite introductory claims about planning goals,
zoning, urban form, housing cost burden, infrastructure finance, smart
cities, and agglomeration. Direct rendering verified citation and return
links. Seven source round trips and eight MDCROP views passed with zero
FLETCH findings. The running count is 2,443 of 2,485 guides, with 42
awaiting their first citation.

## Virology

All ten guides now cite introductory claims about basic concepts,
clinical examples, vaccination, antiviral care, public-health
communication, and an approved gene therapy. Direct rendering verified
citation and return links. Ten source round trips and eleven MDCROP
views passed with zero FLETCH findings. The running count is 2,453 of
2,485 guides, with 32 awaiting their first citation.

## Genomics

The nine guides awaiting their first citation now cite introductory
claims about genome assembly, variation, gene expression, epigenomics,
association studies, an approved therapy, file formats, and
pharmacogenomics. Direct rendering verified citation and return links
for all ten guides, including the previously cited sequencing guide.
Ten source round trips and eleven MDCROP views passed with zero FLETCH
findings. The running count is 2,462 of 2,485 guides, with 23 awaiting
their first citation.

## Cryptography and Structural Engineering

All six Cryptography guides and all five Structural Engineering guides
now cite introductory claims. Direct rendering verified citation and
return links. Eleven source round trips and thirteen MDCROP views
passed with zero FLETCH findings. The running count is 2,473 of 2,485
guides, with 12 awaiting their first citation.

## First inline citation coverage

Added first citations to the final 12 baseline guides across Crosscuts,
Literature, Naturalis, Neuroscience, Nuclear, Puzzle Hunt, and Recovery
Codex. Direct Markdown rendering across the frozen inventory verified
that all 2,485 guides have an inline citation with a matching reference
and return link. Custody checks for Literature, Neuroscience, and
Nuclear passed 21 round trips and 24 MDCROP views with zero FLETCH
findings. Crosscuts, Naturalis, Puzzle Hunt, and Recovery Codex are
outside those module custody checks. Independent claim review and public
verification remain open.

A fresh full local MkDocs build and directory audit confirmed all 2,485
guides have rendered inline citations, all 2,485 are in the search index,
and the 242 directory module pages reach all 2,485. The first-citation
queue is empty. The public homepage and Explore returned HTTP 200,
while the public Guides route still returned HTTP 404. The local MkDocs
build reported existing relative-link and anchor warnings.

## Reader paths and publication evidence

Pointed the homepage AI Engineering link at the module overview and
linked the three regional reading paths from the Art History overview.
Checked the source links and their destination routes and task anchors
against the latest local build, along with the data governance walkthrough.
The citation and directory regression tests passed. Art History passed
12 source round trips and 13 MDCROP views with zero FLETCH findings.

The latest public deployment was the successful Pages run for master
commit 2efe7d21. Its source tree lacks the local Guides generator and
citation renderer. Public homepage and Explore requests returned HTTP
200 and the Guides route returned HTTP 404. The current wave has not
been deployed. The independent claim review and unfamiliar-reader task
checks remain open.

## Citation workflow recheck

The MAXIM and MDKIT working copies of the citation renderer have the
same SHA-256 digest. MAXIM is based on 6d04a80c and MDKIT on 7c74fe59.
The MDKIT citation tool is currently untracked in its working copy.
The six MDKIT citation tests passed, including unknown keys and duplicate
IDs. The MAXIM citation integration test passed under its MkDocs config.

In Chromium 153.0.8010.12, Enter followed the Raft citation to the
reference and followed the return link to the original marker. Pandoc
3.9 with citeproc and the shared bibliography produced a fresh print
export. Text extracted from the A4 PDF included the author, year,
section 5 locator, and full bibliography entry.

## Reader path regression

Rebuilt MkDocs and ran `tests/browser/guides.spec.js` against the rendered
site in Chromium at 1,280 and 390 CSS pixels. All four cases passed. The
homepage opened the AI Engineering overview, the Art History overview led
to the reading paths, and all three regional links reached their guide
sections. The Guides tab and mobile drawer both led to the AI Engineering
module list, and the Agents guide linked back to it. The build still
reported relative-link and anchor warnings elsewhere.

The audit of this build against the frozen inventory found 2,485 guides
with inline citations, 2,485 indexed guides, and 242 directory module
pages covering all guides. The first-citation queue remains empty.

## Explore browser recheck

Generated a fresh Explore index from the rebuilt MkDocs search index with
the locked native `maxim-index` binary. Its 44,738 entries resolved to
exactly the 2,485 audited guide routes after removing fragments and
decoding URL escapes. Served the current web UI with the existing local
WASM adapter and ran all three Explore browser tests successfully. The
390-pixel case opened Explore from the homepage drawer, searched using
the Entropy suggestion, and followed a result to the rendered guide.
The other cases covered a project-prefixed query, module filtering,
empty and invalid searches, and recovery after an index download error.
This was a local search fixture without release packaging.

## Pages citation gate

The Pages workflow now compares the rendered guide audit to the frozen
inventory and fails if a numbered guide lacks an inline citation. It
retains the coverage report and source queue on citation-gate failure.
The current local build passed with 2,485 indexed and reachable guides
and zero missing citations. A one-guide uncited fixture exited with
status 1 and wrote a report with one uncited guide.

The full source packager requires a clean commit. The local generator
preflight also found Python 3.12.10 where the release requires 3.12.16.
The citation gate was exercised against the rendered build.

The Pages gate also reads the compressed Explore index that the browser
downloads. It requires a page-level entry for every rendered numbered
guide and checks that every Explore entry points to a rendered guide.
The local Explore fixture passed with 44,738 entries for exactly 2,485
guides. Fixture checks accepted a percent-encoded guide route and
rejected fragment-only coverage, a missing guide, and an external URL.

## MDKIT citation source checkpoint

Committed the renderer, DOI importer, tests, and usage documentation in
MDKIT as `3d2d28e580777fbfe05277576f508f1e7136f26a`. All six renderer
tests and MAXIM's MkDocs citation integration test passed using CPython
3.12 and MAXIM's locked packages. The MAXIM renderer matched the MDKIT
copy with SHA-256
`eed24ac805a6bc1a5d0fd250af889eec2b96dd7d2ad46563869097d22f14e112`.
This is a local commit. It has not been pushed.

## MAXIM integration checkpoint

Committed the MAXIM renderer, bibliography, search and guide directory
integration, and linked reading-path documents on the local
`wave/citations-navigation-coverage` branch as `43d53263`. One citation
integration case, two guide-directory cases, and three search-build
cases passed before the checkpoint. The corpus article edits, derived
source files, and Pages gate remain in the working tree. This commit is
an integration checkpoint. Publication still requires the full corpus
changes and the outstanding release evidence.

## Rebuilt corpus and search parity

Built the wave working tree based on `97b55ea6` with the locked Python
packages and CPython 3.12.10. Rebuilt the native index and the Explore
WebAssembly adapter using Rust 1.95.0 and wasm-bindgen 0.2.127. The
134 query, 7 constructor, and 10 boundary comparisons agreed on the
same 44,738-entry index. Its uncompressed SHA-256 is
`03ce6a4d818496c770df928b583105a1f4795d42b587e9aca865213d914f552a`.

All nine Playwright cases passed under the local `/MAXIM/` project
prefix, covering citation and footnote keyboard navigation, desktop
and mobile browse paths, Explore search, and download-error recovery.
MkDocs continued to report relative-link and anchor warnings. These
checks used the staged local working-tree build without release packaging.

The rebuilt corpus also passed the Pages coverage audit against the
frozen inventory. All 2,485 rendered guides had inline citations, a
MkDocs search entry, a directory link, and an Explore page entry.

## Rendered link corrections

Corrected the three missing heading anchors reported by the rebuilt
site. The Networking jump links now reach the HTTP version comparison
and QUIC headings. The Security jump link reaches the AES-GCM and
ChaCha20 comparison. In Geochemistry, Lie Groups, and Mathematics,
marked three mathematical expressions as literal so Markdown no longer
turns them into relative links.

Rendered all five changed guides through the configured Markdown
pipeline and checked the resulting links, targets, and literal text.
The four affected modules passed 74 source round trips with zero
registry findings. Explore is staged separately after MkDocs, so its
navigation target still produces a warning in the MkDocs-only phase.

## Corpus source checkpoint

Commit `692d1134` records all 2,485 frozen guides, their updated derived
source artifacts, and the guide-navigation tests. The staged path audit
matched every frozen guide, found no file deletions, and passed
`git diff --cached --check`. Local PROOF cache and last-run manifest
changes were left outside the commit.

Validated the Pages workflow's audit options and ran the post-deploy
HTML and search assertions against the local staged site. All assertions
passed. The public deployment step still requires a Pages run.

## Clean source archive and Python inputs

Packaged the clean detached checkout of
`0ec42ea1453f2bbd7f2caf8740a5d1257fd19ee5` with
`tools/package-source.py`. The archive is 197,939,941 bytes and covers
23,688 Git blobs. `tools/receive-source.py` verified the archive against
the commit and its SHA-256
`ca89e2cd06deb7df830e8d275815d416230f447375b88bd74526f854011795b7`.

In WSL, verified the GitHub Actions Linux Python 3.12.16 binary archive
against its release SHA-256, created an isolated environment, and
installed the committed Python wheels offline with hash checking.
`pip check`, `tools/build_inputs.py`, and `tools/check_python_inputs.py`
passed. The custody check verified 62 bundled artifacts and the locations
of all 29 packages. The complete publication build remains open.

## Packaged Pages build from the source archive

Restored `0ec42ea14` from its verified archive into WSL. Verified the
locked Rust inputs and all-feature Cargo metadata against the restored
vendor tree. Ran `tools/build-site.py` against the restored source with
Python 3.12.16, Rust 1.95.0, and wasm-bindgen 0.2.127. The resulting
633,450,031-byte package passed site custody verification. Build manifest
SHA-256 is `fe3a358cc6dceb0401e1df8643d06e1e7cd551731ea6421701c69c5d218826dc`.

The packaged site's audit found 2,485 cited guides, all reachable in the
directory and indexed in MkDocs and Explore. Native and WASM agreed on
all 151 search checks. The browser run passed 21 cases, including the
complete source download, and exposed a retry assertion hardcoded to an
older index size. With the assertion corrected, all ten lifecycle cases
passed against the same package. The print inventory link correction in
`e26bda476` and the test correction postdate the packaged revision.

## Upstream-aligned package

Merged upstream `2efe7d21` into the wave in a clean checkout and
fast-forwarded the local wave branch to `b64d8b39d`. The merged README
retains the upstream reading paths and the link to MAXIM citation
authoring. The clean commit packaged and restored successfully, with
23,688 source blobs.

Built and verified the 633,426,874-byte Pages package from that
restored commit. Its build manifest SHA-256 is
`92a7ff1f9dff70f758840876582aac9d6343dfa4c8517465060387bbf2a8afa2`.
All 22 browser cases and 151 native/WASM comparisons passed. The
coverage audit found all 2,485 guides in the directory, MkDocs search
and Explore, with zero guides missing an inline citation. The print
inventory correction removed the stale-link warnings. MkDocs still
reports that README is superseded by the homepage and that Explore
is added later in the build.

The public homepage and Explore returned HTTP 200, and Guides returned
HTTP 404. The local package awaits the independent claim and
unfamiliar-reader checks documented in the wave plan.

The [review handoff](REVIEW.md) contains the reader prompts and the
evidence to record against this candidate.

## Art History editorial recheck

Codex compared the three reading paths with the relevant Met object
records and the catalogue entry for object 1990.332. The handscroll
record supports the attribution, date, medium, and later marks. The
tile record supports the probable Kashan origin and distinguishes
the earlier tiles from the twentieth-century crosses. The Benin
catalogue supplies the documented provenance dates, and the object
record supplies the credit line. The guide now names both record
locations. The catalogue citation uses the publisher's publication
page, which offers a PDF and online reading, with the object number
and PDF page in the locator. MkDocs rendered the revised citation.
These edits postdate the packaged candidate and await independent review.

## Data governance example check

Clarified that a restore must replay eligible deletions since the
snapshot, even when the original system recorded those requests as
complete. Executed the new synthetic Python example in CPython 3.12.
It deduplicated 242 raw events to 241 completions, reduced the total to
240 after replay, and verified that repeat replay made no further
change. The existing recovery exercise and new example both rendered
at their expected anchors. The local fixture covers the count and
replay behavior. Reader observation and integration with a real
reporting cache remain outside the recorded evidence.

## Refreshed review package

Built the packaged preview from restored commit `8a7bae9ec` with the
Art History and data governance updates included. Site custody verified
the 633,485,822-byte package. The build manifest SHA-256 is
`90e21dbe62dfee98b8639b58a8739c3a26202de6bbcfc55a48834ffc14314184`.
The coverage audit passed for all 2,485 guides and all 151 native/WASM
comparisons agreed. The parallel browser run missed a worker-close
notification in one test. All 22 tests passed in a serial rerun against
the same package. The current loopback preview is on port 49328.

The follow-up browser test checks that the page has no attached worker
after verifying that the controller called terminate. All 22 tests
passed with five workers against the same package served directly from
WSL on loopback. An earlier run through the Windows server reading the
WSL share encountered aborted connections and was stopped. The reviewer
preview now uses port 49329.

The AI Engineering exercise adds two cases. One gives a correct
answer with a citation to the wrong passage. The other removes the
answer from the approved corpus. The answer key distinguishes the
citation failure, the expected abstention, and the original retrieval
miss. The table and onward links rendered, and all ten module source
round trips passed with no registry findings. This editorial update is
newer than the packaged preview.

## Public release

MAXIM PR #9 merged as `7f0dedcc751d613e80f6e7060b0933c44f0f74fc`.
The production Pages workflow passed the build and deployment jobs.
The live Explore build receipt names the same commit. The production
audit recorded 2,485 cited and indexed guides with complete directory
and Explore coverage. Nine browser tests also passed against public
Pages. The published AI Engineering, data governance, and Art History
routes each showed the latest exercise text.

MDKIT PR #24 published the shared citation tooling. PR #25 published
the PROOF export fix, and MDKIT main passed its CLI and workbench
workflows. The maintainer authorized the MAXIM release without
independent claim review or unfamiliar-reader sessions.
