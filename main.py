"""Entry for make.fun bounty: The One-Sentence Debugging Rule.

The entry is the single debugging rule printed by this program.
"""

RULE = (
    'When a bug "fixes itself," distrust the fix: rerun the failing case '
    "20 times and diff the environment, because an intermittent pass "
    "hides a race condition, not a cure."
)

if __name__ == "__main__":
    print(RULE)
