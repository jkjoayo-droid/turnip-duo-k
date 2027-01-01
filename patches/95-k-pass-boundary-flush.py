#!/usr/bin/env python3
"""local (K7.1): with K_PASSFLUSH=1, every flush point OUTSIDE a render pass
(render pass begin, blits, copies, compute dispatch) cleans and invalidates all
GPU caches, the way TU_DEBUG=flushall does at every flush point. Flushes inside
a render pass (per draw) are left alone, so the cost is per pass, not per draw.
BOTW on nxnative shows stale reads of just-rendered targets on the Adreno 722
that TU_DEBUG=flushall removes."""
import os, sys
NAME = "95-k-pass-boundary-flush.py"
P = "src/freedreno/vulkan/tu_cmd_buffer.cc"
if os.environ.get("K_PASSFLUSH") != "1":
    print(f"{NAME}: K_PASSFLUSH not set; skipped"); sys.exit(0)
s = open(P).read()
old = "   if (TU_DEBUG(FLUSHALL) || cmd_buffer->device->duo_flushall)\n      flushes |= TU_CMD_FLAG_ALL_CLEAN | TU_CMD_FLAG_ALL_INVALIDATE;\n"
new = old + "\n   /* K7.1: full clean + invalidate at flush points outside a render pass */\n   if (cache == &cmd_buffer->state.cache)\n      flushes |= TU_CMD_FLAG_ALL_CLEAN | TU_CMD_FLAG_ALL_INVALIDATE;\n"
if new in s:
    print(f"{NAME}: already applied"); sys.exit(0)
if s.count(old) != 1:
    print(f"{NAME}: ERROR anchor not found exactly once", file=sys.stderr); sys.exit(1)
open(P, "w").write(s.replace(old, new, 1))
print(f"{NAME}: applied")
