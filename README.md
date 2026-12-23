### Hi there

Full-stack developer working mostly with Java, TypeScript and Python. I build products end to end, and I like digging into real bugs in open source projects and sending fixes with tests.

**Portfolio:** [dodoshell.vercel.app](https://dodoshell.vercel.app), with a case study for each project below.

#### Projects

- [**Poltrona**](https://dodoshell.vercel.app/en/work/poltrona): cloud management for hair salons, where the database itself refuses double bookings (Next.js, Supabase, PostgreSQL). [Live](https://poltrona.app)
- [**Corsia**](https://dodoshell.vercel.app/en/work/corsia): exam prep for taxi and chauffeur drivers, with answers graded on the server and idempotent Stripe webhooks (Next.js, Supabase, Stripe). [Live](https://corsia-two.vercel.app)
- [**Sconti Nova**](https://dodoshell.vercel.app/en/work/sconti-nova): Amazon deals verified every hour, built with a partner (Next.js, Supabase, PostgreSQL). [Live](https://www.scontinova.com)
- [**iter**](https://github.com/dodoshell/iter): leave request management with a state-machine approval workflow (Spring Boot, React, PostgreSQL, Docker). [Live demo](https://iter-rosy.vercel.app)
- [**portfolio**](https://github.com/dodoshell/portfolio): the site above, with a three.js shader background (Next.js 16, React 19)

#### Open source contributions

- [The-PR-Agent/pr-agent#4425](https://github.com/The-PR-Agent/pr-agent/pull/4425): make the LiteLLM handler the only retry layer, honouring `Retry-After` (merged)
- [doobidoo/mcp-memory-service#1648](https://github.com/doobidoo/mcp-memory-service/pull/1648): report memory load and save status to Codex through `systemMessage` (merged)
- [doobidoo/mcp-memory-service#1676](https://github.com/doobidoo/mcp-memory-service/pull/1676): make the dashboard's Quality tab actually save its settings (merged)
- [LearningCircuit/local-deep-research#7886](https://github.com/LearningCircuit/local-deep-research/pull/7886): behaviour tests for the Zotero collection picker (merged)
- [btclib-org/btclib#2776](https://github.com/btclib-org/btclib/pull/2776): tests for the signature-operation boundaries (merged)
- [btclib-org/btclib#2821](https://github.com/btclib-org/btclib/pull/2821): `assert_p2tr` names the right witness version, with four new refusal tests (merged)
- [ludo-technologies/pyscn#865](https://github.com/ludo-technologies/pyscn/pull/865): LCOM4 no longer counts inherited method calls as instance state (merged)
- [ludo-technologies/pyscn#866](https://github.com/ludo-technologies/pyscn/pull/866): the single-responsibility rule counts sibling modules as one concern (merged)
- [Rizzo-AI-Academy/rizzo-pii#141](https://github.com/Rizzo-AI-Academy/rizzo-pii/pull/141): fix a torch thread leak on Windows
- [RailtownAI/railtracks#1734](https://github.com/RailtownAI/railtracks/pull/1734): accept local `.avif` attachments (merged)
- [LearningCircuit/local-deep-research#8124](https://github.com/LearningCircuit/local-deep-research/pull/8124): the PDF export renders a table that directly follows text as a table (merged)
- [ludo-technologies/pyscn#874](https://github.com/ludo-technologies/pyscn/pull/874): the deep-nesting suggestion points at the deepest block instead of the `def` line (merged)
- [RailtownAI/railtracks#1765](https://github.com/RailtownAI/railtracks/pull/1765): rewriting a Chroma entry no longer keeps stale chunk metadata (merged)
- [LearningCircuit/local-deep-research#8212](https://github.com/LearningCircuit/local-deep-research/pull/8212): hiding the settings JSON editor saves only the keys that were edited (merged)
- [LearningCircuit/local-deep-research#8213](https://github.com/LearningCircuit/local-deep-research/pull/8213): a failed theme save from the header puts the previous theme back (merged)
- [btclib-org/btclib#2908](https://github.com/btclib-org/btclib/pull/2908): `obfuscate` refuses a huge negative offset with btclib's own error (merged)
- [btclib-org/btclib#2909](https://github.com/btclib-org/btclib/pull/2909): the import test also keeps btclib free of `bip32_descriptors` (merged)
- [spring-projects/spring-session#4150](https://github.com/spring-projects/spring-session/pull/4150): changing a session id removes the old id from the Redis expirations set
- [pmd/pmd#7280](https://github.com/pmd/pmd/pull/7280): `InternalApiUsage` no longer flags `@VisibleForTesting` members used inside their own record or enum (merged)
- [LearningCircuit/local-deep-research#8238](https://github.com/LearningCircuit/local-deep-research/pull/8238): the session-check 503 has the same body whichever check refused the request (merged)
- [mojohaus/flatten-maven-plugin#562](https://github.com/mojohaus/flatten-maven-plugin/pull/562): parent and imported POMs resolve from repositories declared in the POM chain (merged)
- [haydenbleasel/ultracite#864](https://github.com/haydenbleasel/ultracite/pull/864): re-running `init` keeps oxlint's `core` preset first and `anti-slop` last (merged)
- [LearningCircuit/local-deep-research#8274](https://github.com/LearningCircuit/local-deep-research/pull/8274): credentials passed to a log call as bytes or `extra` keys are redacted like the message (merged)
- [LearningCircuit/local-deep-research#8275](https://github.com/LearningCircuit/local-deep-research/pull/8275): an API key followed by a control character is redacted in logged exceptions (merged)
- [btclib-org/btclib#2915](https://github.com/btclib-org/btclib/pull/2915): documentation source links point at `main` instead of `master` (merged)
- [floci-io/floci-az#630](https://github.com/floci-io/floci-az/pull/630): Container Apps environments report a `customDomainVerificationId` (merged)
- [floci-io/floci-az#631](https://github.com/floci-io/floci-az/pull/631): Append Block answers with `Last-Modified` and `x-ms-request-server-encrypted` (merged)
- [The-PR-Agent/pr-agent#4810](https://github.com/The-PR-Agent/pr-agent/pull/4810): generic `password`, `secret` and `token` assignments in CI artifacts are redacted (merged)
- [open-constructs/cdk-terrain#592](https://github.com/open-constructs/cdk-terrain/pull/592): `replaceTriggeredBy` references render without the `${}` Terraform rejects (merged)
- [floci-io/floci-az#649](https://github.com/floci-io/floci-az/pull/649): a plain Container Apps secret no longer keeps an empty `keyVaultUrl` (merged)
- [doobidoo/mcp-memory-service#1932](https://github.com/doobidoo/mcp-memory-service/pull/1932): the startup dependency check accepts the ONNX backend instead of reporting PyTorch as missing (merged)
- [LearningCircuit/local-deep-research#8511](https://github.com/LearningCircuit/local-deep-research/pull/8511): a blocked SearXNG URL is warned about once per research instead of at every step (merged)
- [LearningCircuit/local-deep-research#8532](https://github.com/LearningCircuit/local-deep-research/pull/8532): the SearXNG warning dedup documents and tests what happens after 256 blocked URLs (merged)
- [pmd/pmd#7312](https://github.com/pmd/pmd/pull/7312): `UnusedAssignment` no longer flags the increment in a do-while condition (merged)
- [Pari030/get-ip-by-anydesk#4](https://github.com/Pari030/get-ip-by-anydesk/pull/4): the script runs on Linux too and skips every private address range
- [KaotoIO/kaoto#4417](https://github.com/KaotoIO/kaoto/pull/4417): the properties count badge is an inline element, so it no longer nests a `<div>` inside a `<p>` (merged)
- [ArcadeData/arcadedb#11515](https://github.com/ArcadeData/arcadedb/pull/11515): `CREATE EDGE` renders `UNIDIRECTIONAL` after its `SET`/`CONTENT` body, in the order the parser accepts (merged)
- [LearningCircuit/local-deep-research#8567](https://github.com/LearningCircuit/local-deep-research/pull/8567): a research that finishes just as Cancel is pressed stays completed instead of being marked suspended (merged)
- [pmd/pmd#7330](https://github.com/pmd/pmd/pull/7330): `InsecureCryptoIv` and `HardCodedCryptoKey` catch a hard-coded key or IV passed as `this.field` (merged)
- [equinor/ert#14968](https://github.com/equinor/ert/pull/14968): the storage server shuts down right away instead of waiting out a TLS timeout (merged)
- [open-constructs/cdk-terrain#609](https://github.com/open-constructs/cdk-terrain/pull/609): a bundled asset whose hash is unchanged reuses its artifact instead of rebuilding on every synth (merged)
- [open-constructs/cdk-terrain-docs#41](https://github.com/open-constructs/cdk-terrain-docs/pull/41): the assets page explains when a bundled asset is rebuilt and how to force a rebuild (merged)
- [EvoScientist/EvoScientist#810](https://github.com/EvoScientist/EvoScientist/pull/810): file tools reach a folder named like the workspace, and deleting the workspace root is refused (merged)
- [ludo-technologies/pyscn#889](https://github.com/ludo-technologies/pyscn/pull/889): a package `__init__.py` that only re-exports its submodules is no longer flagged by the single-responsibility rule (merged)
- [ludo-technologies/pyscn#890](https://github.com/ludo-technologies/pyscn/pull/890): LCOM4 treats a method using a computed `getattr` over a class-level name table as stateless (merged)
- [ciscoheat/sveltekit-superforms#707](https://github.com/ciscoheat/sveltekit-superforms/pull/707): `superValidate(url)` reads only the search params in the schema, so other params don't rerun the load function
- [apache/maven#13988](https://github.com/apache/maven/pull/13988): an imported BOM keeps its input locations even when an extension imported it first without location tracking (merged)
- [apache/maven-mvnd#1944](https://github.com/apache/maven-mvnd/pull/1944): Ctrl+C cancels right away, also before the client is connected to a daemon
- [btclib-org/btclib#3131](https://github.com/btclib-org/btclib/pull/3131): utreexo reads a leaf count or position as a plain `int` before its range check (merged)
- [doobidoo/mcp-memory-service#2043](https://github.com/doobidoo/mcp-memory-service/pull/2043): the dashboard reports a finished or failed scheduled consolidation on its status island (merged)
- [Cotal-AI/Cotal#7113](https://github.com/Cotal-AI/Cotal/pull/7113): `cotal doctor auth --fix` says there is nothing to repair in an open space's root instead of refusing (merged)
- [rollerderby/scoreboard#1033](https://github.com/rollerderby/scoreboard/pull/1033): undoing a timeout brings back the 5 second warning before the next jam (merged)
- [LearningCircuit/local-deep-research#8825](https://github.com/LearningCircuit/local-deep-research/pull/8825): a boolean setting set to "disabled" or to an unknown word follows the default instead of turning on (merged)
- [EvoScientist/EvoScientist#861](https://github.com/EvoScientist/EvoScientist/pull/861): Ctrl+C stops the deploy server even when deploy's output is piped to a program that has exited (merged)
- [open-constructs/cdk-terrain#636](https://github.com/open-constructs/cdk-terrain/pull/636): bindings for a list of lists or a map of lists of objects compile (merged)
- [ludo-technologies/pyscn#905](https://github.com/ludo-technologies/pyscn/pull/905): the expression after `yield from` counts toward complexity and LCOM4 like the one after `return` (merged)
- [LearningCircuit/local-deep-research#11055](https://github.com/LearningCircuit/local-deep-research/pull/11055): a source URL with a backslash in its host part is no longer grouped under a different host
- [open-constructs/cdk-terrain#671](https://github.com/open-constructs/cdk-terrain/pull/671): with no terraform installed, the CLI no longer prints error noise and an install link before the real error (merged)
- [mliebelt/pgn-viewer#827](https://github.com/mliebelt/pgn-viewer/pull/827): the published package includes the TypeScript declarations it points to (merged)
- [floci-io/floci-az#1006](https://github.com/floci-io/floci-az/pull/1006): AKS clusters keep and return `disableLocalAccounts`, `aadProfile` and `nodeProvisioningProfile` (merged)
- [repowise-dev/repowise#7449](https://github.com/repowise-dev/repowise/pull/7449): a mirror folder URL with a query string gets the web bundle name in its path, not after the query (merged)
- [LearningCircuit/local-deep-research#11062](https://github.com/LearningCircuit/local-deep-research/pull/11062): a failed source save logs only the scheme and host of its URL, not tokens in the path or query (merged)
- [repowise-dev/repowise#7458](https://github.com/repowise-dev/repowise/pull/7458): test classification reads pytest 9's `pytest.toml`, `.pytest.toml` and `[tool.pytest]` (merged)
- [ModelTC/LightLLM#1872](https://github.com/ModelTC/LightLLM/pull/1872): a disk offload batch that doesn't fit the CPU cache's queue is skipped instead of half-written with its pages left pinned
- [eXist-db/exist#7185](https://github.com/eXist-db/exist/pull/7185): a union of elements and attributes of a constructed document comes back in document order, each attribute after its element (merged)
- [DIGI-UW/OpenELIS-Global-2#5564](https://github.com/DIGI-UW/OpenELIS-Global-2/pull/5564): a Rolling Window QC control lot keeps the window size it was saved with instead of falling back to 20 (merged)
- [open-constructs/cdk-terrain#675](https://github.com/open-constructs/cdk-terrain/pull/675): after `convert`, the CLI goes back to the log level it started with, including debug when logging to a file (merged)
- [chocoteam/choco-solver#1318](https://github.com/chocoteam/choco-solver/pull/1318): `cumulative` keeps the solutions where a task can last zero time
- [ludo-technologies/pyscn#906](https://github.com/ludo-technologies/pyscn/pull/906): layer violations and import cycles report the file and line of their import (merged)
- [unicef/adt-studio#1390](https://github.com/unicef/adt-studio/pull/1390): image upload refusals are shown in the interface language instead of always in English (merged)
- [eXist-db/exist#7188](https://github.com/eXist-db/exist/pull/7188): a path step that lists several expressions returns the nodes of a stored document in document order
- [unovue/reka-ui#3652](https://github.com/unovue/reka-ui/pull/3652): the date range picker stays on the month where the end date was picked
- [bootstrap-vue-next/bootstrap-vue-next#3404](https://github.com/bootstrap-vue-next/bootstrap-vue-next/pull/3404): `BAlert` and `BToast` stay visible with VueUse 15 instead of hiding themselves right away (merged)
- [apache/nullaway#2267](https://github.com/apache/nullaway/pull/2267): a null check on an element of a final array is no longer trusted inside a lambda or anonymous class
- [workadventure/workadventure#7273](https://github.com/workadventure/workadventure/pull/7273): in the map editor, a colliding object can be placed over a meeting or desk area (merged)
- [DSheirer/sdrtrunk#3025](https://github.com/DSheirer/sdrtrunk/pull/3025): the NXDN channel editor saves the talker alias encoding
- [unicef/adt-studio#1391](https://github.com/unicef/adt-studio/pull/1391): image uploads read the real JPEG and PNG size, and refuse a file whose size can't be read
- [docling-project/docling#6041](https://github.com/docling-project/docling/pull/6041): Excel percentages are rounded the same way at any decimal precision
- [ioBroker/ioBroker.admin#3826](https://github.com/ioBroker/ioBroker.admin/pull/3826): admin no longer crashes when an answer arrives for a closed tab (merged)
- [eXist-db/exist#7193](https://github.com/eXist-db/exist/pull/7193): a simple map in a predicate selects the right nodes on stored documents
- [sirkirby/unifi-mcp#1324](https://github.com/sirkirby/unifi-mcp/pull/1324): the Protect server connects even when an Intercom Viewer reports a malformed anonymous device id (merged)
- [DSheirer/sdrtrunk#3033](https://github.com/DSheirer/sdrtrunk/pull/3033): the web server's Aliases tab says Category instead of Group, like the desktop app
- [workadventure/workadventure#7278](https://github.com/workadventure/workadventure/pull/7278): leaving a megaphone area before its space is joined no longer leaves the speaker or listener role on (merged)
- [LearningCircuit/local-deep-research#11407](https://github.com/LearningCircuit/local-deep-research/pull/11407): the SBOM workflow no longer stops on published releases trying to upload release assets (merged)
- [unicef/adt-studio#1392](https://github.com/unicef/adt-studio/pull/1392): each Speech review chip names its output, so audio and word timings no longer both read "Needs review"
- [apache/maven-surefire#3689](https://github.com/apache/maven-surefire/pull/3689): tests running on an older JDK than Maven resolve the module path for their own Java version, so multi-release dependencies stay on it
- [econ-ark/HARK#1950](https://github.com/econ-ark/HARK/pull/1950): `MarkovProcess` draws all agents' next states in one batch, about 30 times faster, with the same random numbers as before (merged)
- [kubevela/kubevela#8093](https://github.com/kubevela/kubevela/pull/8093): the last-applied size check counts the timestamp as written, so objects just under the annotation limit keep their record
- [repowise-dev/repowise#7870](https://github.com/repowise-dev/repowise/pull/7870): a Kotlin import of a name declared in several files lets the receiver pick the right extension, so the call gets its edge (merged)
- [neilotoole/sq#2111](https://github.com/neilotoole/sq/pull/2111): a percent-escaped Databricks host keeps its escaping when sq rewrites the location, so reading it back gives the same host (merged)
- [study8677/awesome-architecture#76](https://github.com/study8677/awesome-architecture/pull/76): the site search no longer opens a result on the Enter that confirms Chinese IME text
- [LearningCircuit/local-deep-research#11611](https://github.com/LearningCircuit/local-deep-research/pull/11611): attachment previews keep the uploaded files open until the worker has read them, even after a disconnect
- [FPGA-Research/FABulous#1317](https://github.com/FPGA-Research/FABulous/pull/1317): the generated top wrapper no longer connects a user clock port that the FPGA fabric does not have
- [FPGA-Research/FABulous#1318](https://github.com/FPGA-Research/FABulous/pull/1318): the top wrapper configures the border rows whenever the bitstream includes them, so the configuration loads correctly
