import builtins

import pytest

from prank import reaper as reaper_module


def test_reaper_raises_selected_builtin_exception(monkeypatch):
	captured_candidates = []

	def choose_zero_division(candidates):
		captured_candidates.extend(candidates)
		return ZeroDivisionError

	monkeypatch.setattr(reaper_module.random, "choice", choose_zero_division)

	with pytest.raises(ZeroDivisionError):
		reaper_module.reaper()

	assert ZeroDivisionError in captured_candidates
	assert UserWarning not in captured_candidates
	assert Warning not in captured_candidates
	base_exception_group = getattr(builtins, "BaseExceptionGroup", None)
	if base_exception_group is not None:
		assert base_exception_group not in captured_candidates


def test_reaper_returns_true_when_want_die_is_false_and_lucky(monkeypatch):
	monkeypatch.setattr(reaper_module.random, "random", lambda: 0.9)

	assert reaper_module.reaper(want_die=False) is True


def test_reaper_raises_when_want_die_is_false_and_unlucky(monkeypatch):
	monkeypatch.setattr(reaper_module.random, "random", lambda: 0.1)
	monkeypatch.setattr(reaper_module.random, "choice", lambda candidates: RuntimeError)

	with pytest.raises(RuntimeError):
		reaper_module.reaper(want_die=False)


def test_reaper_works_when_base_exception_group_is_unavailable(monkeypatch):
	monkeypatch.delattr(builtins, "BaseExceptionGroup", raising=False)
	monkeypatch.setattr(reaper_module.random, "choice", lambda candidates: ValueError)

	with pytest.raises(ValueError):
		reaper_module.reaper()
