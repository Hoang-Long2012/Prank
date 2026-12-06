import builtins
import importlib.util
import sys
from pathlib import Path

import prank
from prank import i18n


def run_hook(exception_type):
	exception = exception_type()
	prank.excepthook(exception_type, exception, None)
	return getattr(exception, "__notes__", [])


def test_specific_exception_uses_its_message_pool(monkeypatch):
	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)
	monkeypatch.setattr(prank.random, "choice", lambda values: values[0])

	notes = run_hook(ZeroDivisionError)

	assert len(notes) == 1
	assert notes[0] in prank.exception_messages[ZeroDivisionError]


def test_specific_exception_can_use_a_general_message(monkeypatch):
	def choose_general(values):
		return values[1] if len(values) == 2 else values[0]

	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)
	monkeypatch.setattr(prank.random, "choice", choose_general)

	notes = run_hook(ZeroDivisionError)

	assert len(notes) == 1
	assert notes[0] in prank.random_messages


def test_subclass_exception_prefers_most_specific_mro_entry(monkeypatch):
	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)
	monkeypatch.setattr(prank.random, "choice", lambda values: values[0])

	notes = run_hook(FileNotFoundError)

	assert len(notes) == 1
	assert notes[0] in prank.exception_messages[FileNotFoundError]


def test_tuple_exception_entry_matches_mapped_type(monkeypatch):
	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)
	monkeypatch.setattr(prank.random, "choice", lambda values: values[0])

	notes = run_hook(ModuleNotFoundError)

	assert len(notes) == 1
	assert notes[0] in prank.exception_messages[(ImportError, ModuleNotFoundError)]


def test_unmapped_exception_uses_a_general_message(monkeypatch):
	class CustomError(Exception):
		pass

	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)
	monkeypatch.setattr(prank.random, "choice", lambda values: values[0])

	notes = run_hook(CustomError)

	assert len(notes) == 1
	assert notes[0] in prank.random_messages


def test_rare_message_can_override_specific_message(monkeypatch):
	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 0.005)
	monkeypatch.setattr(prank.random, "choice", lambda values: values[0])

	notes = run_hook(ZeroDivisionError)

	assert len(notes) == 1
	assert notes[0] in prank.rare_messages


def test_ultra_rare_message_can_override_specific_message(monkeypatch):
	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 0.0005)
	monkeypatch.setattr(prank.random, "choice", lambda values: values[0])

	notes = run_hook(ZeroDivisionError)

	assert len(notes) == 1
	assert notes[0] in prank.ultra_rare_messages


def test_warning_does_not_add_a_prank_note(monkeypatch, capsys):
	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)

	assert run_hook(UserWarning) == []
	assert capsys.readouterr().err == ""


def test_excepthook_translates_selected_note(monkeypatch):
	monkeypatch.setattr(prank, "old_hook", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)
	monkeypatch.setattr(prank.random, "choice", lambda values: values[0])
	monkeypatch.setattr(prank, "translate", lambda message: f"[vi] {message}")

	notes = run_hook(ZeroDivisionError)

	assert len(notes) == 1
	assert notes[0].startswith("[vi] ")


def test_old_hook_is_called_after_note_is_added(monkeypatch):
	calls = []
	exception = ZeroDivisionError()

	def old_hook(exc_type, exc_value, exc_tb):
		calls.append((exc_type, exc_value, exc_tb, list(getattr(exc_value, "__notes__", []))))

	monkeypatch.setattr(prank, "old_hook", old_hook)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)
	monkeypatch.setattr(prank.random, "choice", lambda values: values[0])

	prank.excepthook(ZeroDivisionError, exception, None)

	assert len(calls) == 1
	assert calls[0][0] is ZeroDivisionError
	assert calls[0][1] is exception
	assert calls[0][2] is None
	assert len(calls[0][3]) == 1


def test_install_and_uninstall_manage_the_system_hook(monkeypatch, capsys):
	original_hook = sys.excepthook
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)

	prank.install()
	first_err = capsys.readouterr().err.strip()
	assert first_err == "Welcome, hope the bug comes your way."
	assert prank.is_installed()
	assert sys.excepthook is prank.excepthook

	# Calling install again when already installed should be a no-op.
	prank.install()
	assert capsys.readouterr().err == ""
	assert prank.old_hook is original_hook

	prank.uninstall()
	second_err = capsys.readouterr().err.strip()
	assert second_err == "Goodbye, hope you had fun."
	assert not prank.is_installed()
	assert sys.excepthook is original_hook

	# Calling uninstall again when not installed should be a no-op.
	prank.uninstall()
	assert capsys.readouterr().err == ""


def test_uninstall_when_old_hook_is_none_leaves_excepthook_unchanged(monkeypatch, capsys):
	monkeypatch.setattr(sys, "excepthook", None)
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 1)

	prank.install()
	assert prank.old_hook is None
	assert sys.excepthook is prank.excepthook

	prank.uninstall()
	capsys.readouterr()
	assert not prank.is_installed()
	assert prank.old_hook is None
	assert sys.excepthook is prank.excepthook


def test_install_and_uninstall_rare_messages(monkeypatch, capsys):
	monkeypatch.setattr(i18n, "_translation", None)
	monkeypatch.setattr(prank.random, "random", lambda: 0.0005)

	try:
		prank.install()
		assert capsys.readouterr().err.strip() == "You shouldn't have installed me."

		prank.uninstall()
		assert capsys.readouterr().err.strip() == "Goodbye. See you after the next bug."
	finally:
		if prank.is_installed():
			prank.uninstall()


def test_install_passes_language_and_leaves_hook_unchanged_on_error(monkeypatch):
	original_hook = sys.excepthook
	monkeypatch.setattr(i18n, "locale_dir", "/nonexistent-locale-dir")

	try:
		try:
			prank.install("xx")
		except i18n.LanguageNotFoundError:
			pass
		else:
			raise AssertionError("Expected LanguageNotFoundError")

		assert not prank.is_installed()
		assert sys.excepthook is original_hook
	finally:
		if prank.is_installed():
			prank.uninstall()


def test_exception_names_missing_from_builtins_are_skipped(monkeypatch):
	optional_names = ("ImportCycleError", "PythonFinalizationError")
	removed = {
		name: getattr(builtins, name)
		for name in optional_names
		if hasattr(builtins, name)
	}
	for name in optional_names:
		monkeypatch.delattr(builtins, name, raising=False)

	source = Path(prank.__file__)
	spec = importlib.util.spec_from_file_location(
		"prank_compat_test",
		source,
		submodule_search_locations=[str(source.parent)],
	)
	assert spec is not None
	assert spec.loader is not None
	module = importlib.util.module_from_spec(spec)
	monkeypatch.setitem(sys.modules, "prank_compat_test", module)
	spec.loader.exec_module(module)

	assert ZeroDivisionError in module.exception_messages
	for name in optional_names:
		if name in removed:
			assert removed[name] not in module.exception_messages
