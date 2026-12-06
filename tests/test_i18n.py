import gettext
import struct

import pytest

from prank import i18n


def write_mo_file(path, translations):
	"""Write a minimal GNU .mo binary catalog for testing."""
	entries = {"": "Content-Type: text/plain; charset=UTF-8\n", **translations}
	encoded = sorted(
		(orig.encode("utf-8"), trans.encode("utf-8"))
		for orig, trans in entries.items()
	)

	count = len(encoded)
	orig_table_offset = 28
	trans_table_offset = orig_table_offset + count * 8
	strings_offset = trans_table_offset + count * 8

	orig_table = []
	trans_table = []
	string_blobs = bytearray()

	for orig, _ in encoded:
		orig_table.append((len(orig), strings_offset + len(string_blobs)))
		string_blobs.extend(orig + b"\x00")

	for _, trans in encoded:
		trans_table.append((len(trans), strings_offset + len(string_blobs)))
		string_blobs.extend(trans + b"\x00")

	header = struct.pack(
		"<7I",
		0x950412DE,
		0,
		count,
		orig_table_offset,
		trans_table_offset,
		0,
		0,
	)
	table_bytes = b"".join(struct.pack("<2I", length, offset) for length, offset in orig_table + trans_table)

	path.parent.mkdir(parents=True, exist_ok=True)
	path.write_bytes(header + table_bytes + bytes(string_blobs))


def test_n_marker_returns_message_unchanged():
	assert i18n.N_("Math is hard.") == "Math is hard."


def test_get_languages_returns_empty_when_locale_dir_missing(tmp_path, monkeypatch):
	monkeypatch.setattr(i18n, "locale_dir", str(tmp_path / "missing"))

	assert i18n.get_languages() == []


def test_get_languages_lists_only_directories_with_compiled_mo(tmp_path, monkeypatch):
	write_mo_file(
		tmp_path / "vi" / "LC_MESSAGES" / "prank.mo",
		{"Math is hard.": "Toán khó thật."},
	)
	(tmp_path / "fr" / "LC_MESSAGES").mkdir(parents=True)
	(tmp_path / "notes.txt").write_text("ignored", encoding="utf-8")
	monkeypatch.setattr(i18n, "locale_dir", str(tmp_path))

	assert i18n.get_languages() == ["vi"]


def test_get_translation_allows_english_without_locale_files(tmp_path, monkeypatch):
	monkeypatch.setattr(i18n, "locale_dir", str(tmp_path / "missing"))

	translation = i18n.get_translation("EN")

	assert isinstance(translation, gettext.NullTranslations)
	assert translation.gettext("Math is hard.") == "Math is hard."


def test_get_translation_raises_for_missing_language(tmp_path, monkeypatch):
	monkeypatch.setattr(i18n, "locale_dir", str(tmp_path))

	with pytest.raises(i18n.LanguageNotFoundError):
		i18n.get_translation("vi")


def test_load_translation_and_translate_use_compiled_mo(tmp_path, monkeypatch):
	write_mo_file(
		tmp_path / "vi" / "LC_MESSAGES" / "prank.mo",
		{"Math is hard.": "Toán khó thật."},
	)
	monkeypatch.setattr(i18n, "locale_dir", str(tmp_path))
	monkeypatch.setattr(i18n, "_translation", None)

	assert i18n.translate("Math is hard.") == "Math is hard."

	i18n.load_translation("VI")

	assert i18n.translate("Math is hard.") == "Toán khó thật."
	assert i18n.translate("Untranslated") == "Untranslated"
