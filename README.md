I fix the bugs that are hard to see, in code I didn't write.

<!-- stats:start -->**94** pull requests merged in **44** open source projects<!-- stats:end -->, in Java, Python and TypeScript. Three of them:

**Apache Maven.** In a multi-module build, a dependency whose version came from an imported BOM sometimes lost the record of where that version was declared, depending on which folder the build started from. A build extension imported the same BOM first, without location tracking, and Maven cached that copy for the whole session. Builds that track locations now get a cache entry of their own. [#13988](https://github.com/apache/maven/pull/13988)

**Equinor ERT.** Stopping the storage server always ran out the full graceful-shutdown timeout. The timeout wasn't the problem: over TLS, uvicorn waited for the GUI's idle keep-alive connections to finish the close handshake, which an idle client never does. The GUI now closes its client before stopping the server. [#14968](https://github.com/equinor/ert/pull/14968)

**WorkAdventure.** A player who walked out of a megaphone area while it was still connecting kept the speaker or listener role. The join had been started without the area's abort signal, so it completed after the leave handler had run and registered the zone anyway. [#7278](https://github.com/workadventure/workadventure/pull/7278)

I also build products end to end: [Poltrona](https://poltrona.app), salon booking where the database itself refuses double bookings; [Corsia](https://corsia-two.vercel.app), exam prep with answers graded on the server; [Sconti Nova](https://www.scontinova.com), Amazon deals checked every hour. Case studies on [dodoshell.vercel.app](https://dodoshell.vercel.app).

#### Latest merged
<!-- latest:start -->
- 2026-12-29 · **web-fragments/web-fragments** · [fix(reframed): support the is option of createElement() in fragments](https://github.com/web-fragments/web-fragments/pull/494)
- 2026-12-28 · **ustaxes/UsTaxes** · [Fix EIC values for Y2020-Y2024](https://github.com/ustaxes/UsTaxes/pull/2804)
- 2026-12-28 · **igerber/diff-diff** · [fix(bacon, lwdid, prep): warn when every unit misses the same number of periods](https://github.com/igerber/diff-diff/pull/1299)
<!-- latest:end -->

To talk about a project, [open an issue](https://github.com/dodoshell/dodoshell/issues/new).
