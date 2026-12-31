# Local interruption drill

Run in Bash from any scratch parent. Only the child shell is timed out. The directory survives even a crash before an owner can be written. In that window treat an empty directory as occupied too.

```bash
(
cd "$(mktemp -d)" || exit
timeout 1 bash -c 'mkdir R && echo first >R/owner && echo incomplete >R/check && sleep 5'
echo "first exit $?"
mkdir R 2>/dev/null && echo "unexpected duplicate"
echo "duplicate exit $?"
cat R/owner R/check
test -f R/approved && echo "unexpected release"
echo "approval gate exit $?"
mv R interrupted && mkdir R && echo replacement >R/owner
cat R/owner interrupted/check
)
```

The observer confirmed timeout before retiring the reservation. In production inspect the process, outstanding effects, source pin and surviving artifacts before recording reassignment. With unknown liveness leave blocked. A missing approval file models an absent decision only. File presence would be insufficient proof of authority. Recovery here permits reassessment only.

## Observation

[Recorded output](drill.log) shows exit 124, a refused second claim (1), preserved owner and partial check, an absent permission (1) and a successful explicit replacement retaining the incomplete result. One sequential contender against an orphan on local disk. No simultaneous writers, remote lease or protection against a worker bypassing the rule was tested.

During real work red regression runs were expected. Neither those nor an incomplete check count as a final verification failure. The C environment gate held throughout initial dispatch. The coordinator exit is a separate planned interruption with persistent state. These cases do not establish recovery after loss of the underlying disk.
