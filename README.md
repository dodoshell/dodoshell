I fix the bugs that are hard to see, in code I didn't write.

<!-- stats:start -->**99** pull requests merged in **46** open source projects<!-- stats:end -->, in Java, Python and TypeScript. Three of them:

**Apache Maven.** In a multi-module build, a dependency whose version came from an imported BOM sometimes lost the record of where that version was declared, depending on which folder the build started from. A build extension imported the same BOM first, without location tracking, and Maven cached that copy for the whole session. Builds that track locations now get a cache entry of their own. [#13988](https://github.com/apache/maven/pull/13988)

**Equinor ERT.** Stopping the storage server always ran out the full graceful-shutdown timeout. The timeout wasn't the problem: over TLS, uvicorn waited for the GUI's idle keep-alive connections to finish the close handshake, which an idle client never does. The GUI now closes its client before stopping the server. [#14968](https://github.com/equinor/ert/pull/14968)

**WorkAdventure.** A player who walked out of a megaphone area while it was still connecting kept the speaker or listener role. The join had been started without the area's abort signal, so it completed after the leave handler had run and registered the zone anyway. [#7278](https://github.com/workadventure/workadventure/pull/7278)

I also build products end to end: [Poltrona](https://poltrona.app), salon booking where the database itself refuses double bookings; [Corsia](https://corsia-two.vercel.app), exam prep with answers graded on the server; [Sconti Nova](https://www.scontinova.com), Amazon deals checked every hour. Case studies on [dodoshell.vercel.app](https://dodoshell.vercel.app).

#### Latest merged
<!-- latest:start -->
- 2026-12-31 · **mrwogu/promptscript** · [fix(core): do not warn about the short AGENTS.md of github](https://github.com/mrwogu/promptscript/pull/1494)
- 2026-12-31 · **duriantaco/skylos** · [fix(deadcode): keep private methods that a subclass calls through self](https://github.com/duriantaco/skylos/pull/1451)
- 2026-12-29 · **eXist-db/exist** · [[bugfix] Put stored nodes of a sequence path step in document order](https://github.com/eXist-db/exist/pull/7188)
<!-- latest:end -->

To talk about a project, [open an issue](https://github.com/dodoshell/dodoshell/issues/new).
