## Summary

<!-- Explain what you changed, why it deserves to exist, and link the related issue. Please keep this clearer than your average traceback. -->

## Testing

<!-- "It worked on my machine" is not a test runner, though it is a great origin story for most bugs. -->

- [ ] `git diff --check`
- [ ] `uv run validate-pyproject pyproject.toml`
- [ ] `uv run pytest`
- [ ] `uv run ruff check`
- [ ] `uv run ty check`

## Checklist

- [ ] The change is focused, clean, and the joke actually lands (or at least doesn't crash the crash handler).
- [ ] I did not accidentally make Prank useful, enterprise-ready, or dependent on a 50 MB library for one punchline.
- [ ] I reviewed the diff for stray debug `print()`s, unrelated edits, and collateral emotional damage.
- [ ] I linked the related issue, if one exists outside of my head.

## Additional context

<!-- Compatibility quirks, edge cases, or confessions reviewers should know before hitting approve. Surprises belong in exception notes, not in the diff. -->
