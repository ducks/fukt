# Startup and STATUS

**Trigger and owner** — coordinator opening a session or answering a status request. Class A. Follow [AGENTS](../AGENTS.md) first. Use only live state and primary records needed for the requested scope.

1. Read UTC time and identify decision dates, due handbacks and any competing claims. Compare grants, owners and outstanding reviews. Flag contradictions immediately.
2. For affected local projects use `git -C ../NAME rev-parse HEAD` and `git --no-optional-locks -C ../NAME status --porcelain` with a reviewed sibling path. Compare with the recorded pin. Check the relevant issue and exact CI SHA via [intake](intake.md) if needed. Never pull, switch branches or clean a sibling.
3. Treat elapsed grants, unexplained active claims, changed pins, new failed checks and unverifiable external status as reasons to hold affected work. Distinguish local state from public default branch. Reconfirm even a same-day observation before execution.
4. Give active owners, checked outcomes awaiting decisions, blockers, uncertainties and next authorized action. Mark evidence as observed now, historical, inferred, decided or unknown. For example a missing CLI on this host says nothing about remote availability.

Finish STATUS without writing or running engineering commands. For other requests continue only in that mode. If no reader can reconcile conflicting sources, give Jake the specific discrepancy.
