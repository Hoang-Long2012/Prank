import gettext
import os

import langcodes

locale_dir = os.path.join(os.path.dirname(__file__), "locale")
_translation = None

class LanguageNotFoundError(LookupError):
	pass

def N_(message):
	return message

def get_languages():
	languages = []
	if not os.path.isdir(locale_dir):
		return languages
	for language in os.listdir(locale_dir):
		mo_file = os.path.join(locale_dir, language, "LC_MESSAGES", f"{__package__}.mo")
		if os.path.isfile(mo_file):
			languages.append(language)
	return languages

def get_translation(language):
	language = langcodes.standardize_tag(language)
	if language != "en" and language not in get_languages():
		raise LanguageNotFoundError(
			f"Language {language!r} does not exist."
		)
	# ty: ignore[no-matching-overload]
	return gettext.translation(
		domain=__package__,
		localedir=locale_dir,
		languages=[language],
		fallback=True,
	)

def load_translation(language):
	global _translation
	_translation = get_translation(language)

def translate(message):
	if _translation is None:
		return message
	return _translation.gettext(message)
