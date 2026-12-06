# Changelog

## 0.2.0
- Added more general, rare, and ultra-rare messages.
- Specific exceptions can now also receive a message from the general message pool.
- Exception message registration now resolves built-in exception names at runtime, preserving compatibility when a class is unavailable in the current Python version.
- Added dedicated messages for `ImportCycleError` and `PythonFinalizationError` when supported by the interpreter.
- Switched `excepthook` to attach messages via `exc_value.add_note()` before invoking the previous exception hook, matching the most specific exception type in `__mro__`.
- Added `prank.i18n` translation support and the `language` parameter on `prank.install(language="en")` (normalized with `langcodes`, raising `LanguageNotFoundError` when unavailable).
- Added `prank.reaper.reaper(want_die=True)` to raise a random built-in exception.

## 0.1.6
- **Feature**: Each exception now has multiple random message variants.
  - Every exception type now displays a different sarcastic message each time it occurs.
  - 48 different exception types covered with 6+ unique messages each.
  - Random selection ensures users never see the same message twice in a row.
- Improved emotional damage delivery for better debugging experience.
- Over 300+ unique exception messages total.

## 0.1.5
- Hotfix for 0.1.4.

## 0.1.4
- Some internal changes.

## 0.1.3
- Documentation-only release: Fix link in README.

## 0.1.2
- Update documentation and package information.

## 0.1.1
- Added docstring for functions.

## 0.1.0
- First stable version.
