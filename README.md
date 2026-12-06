# prank

![PyPI Downloads](https://static.pepy.tech/personalized-badge/prank?period=total&units=ABBREVIATION&left_color=BLACK&right_color=GREEN&left_text=downloads)

Turns every uncaught exception into emotional damage.

> Tested on countless unfortunate exceptions.
>
> Side effects may include laughter, frustration, and questioning your life choices.

> ⚠️ If you use this in production, we need to have a serious talk, dude.

## Features

- Does absolutely nothing useful.
- Compatible with your worst debugging session.
- Minimal dependencies (`langcodes`).
- Zero configuration.
- Zero benefits.
- Maximum emotional damage.
- Attaches sarcastic messages directly as Python exception notes (`__notes__`).
- Supports localized messages via `gettext` translations.
- Rare (1%) and Ultra Rare (0.1%) messages.
- Every exception has multiple sarcastic message variants.
- Over 300 unique messages across common exception types.
- Makes every crash a little more memorable.
- Makes Python just a little bit more sarcastic.

## Installation

```bash
pip install prank
```

No restart required.

Emotional damage starts immediately.

## Usage

```python
import prank

prank.install()
```

Congratulations.

Your future exceptions are no longer alone.

Now wait for your next bug.

## Example

Possible outputs:

```text
Traceback (most recent call last):
...
ZeroDivisionError: division by zero

Math is hard.
```

```text
RuntimeError: Oops

Who wrote this code?
```

Or maybe...

```text
AttributeError: ...

Maybe None isn't what you thought it was.
```

The same exception can also produce a different sarcastic message on another run:

```text
ZeroDivisionError: division by zero

The calculator has left the building.
```

```text
FileNotFoundError: [Errno 2] No such file or directory: 'config.yaml'

This path has entered the witness protection program.
```

Or, if you're incredibly lucky...

```text
Developer console unlocked.
```

## API

```python
prank.install(language="en")
```

Enable prank mode using the specified language tag (normalized with `langcodes`, defaulting to `"en"`). Raises `prank.i18n.LanguageNotFoundError` if a non-English language has no compiled translation available.

```python
prank.uninstall()
```

Disable prank mode.

```python
prank.is_installed()
```

Returns whether prank is currently installed.

```python
from prank.i18n import get_languages

get_languages()
```

Returns a list of language codes with compiled `.mo` translations available in the package locale directory.

```python
from prank.reaper import reaper

reaper(want_die=True)
```

Raises a random built-in exception (excluding `BaseExceptionGroup` and `Warning` subclasses). Pass `want_die=False` for a 50% chance of surviving and returning `True`.

## FAQ

**Does it fix bugs?**

No.

**Does it improve debugging?**

Also no.

**Then what's the point?**

Because debugging is already painful. It might as well be funny.

**Is this a serious project?**

No.

**Is this a joke?**

Yes.

**Then why is the code actually well-written?**

...

**Can I disable it?**

Yes.

```python
prank.uninstall()
```

## License

Licensed under the [MIT License](https://github.com/Hoang-Long2012/Prank/blob/main/LICENSE).

No warranty.

Especially emotional warranty.

Read more in the disclaimer [here](https://github.com/Hoang-Long2012/Prank/blob/main/DISCLAIMER.md).
