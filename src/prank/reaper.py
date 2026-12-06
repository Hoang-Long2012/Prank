"""A tiny utility that lets fate decide whether your code lives or dies."""
import builtins
import random


def reaper(want_die=True):
	"""Randomly raises a built-in exception.

	If ``want_die`` is False, the function has a 50% chance of returning True instead of raising an exception.

	Args:
		want_die: Whether to always raise an exception.

	Returns:
		True if the function decides to spare the caller.

	Raises:
		BaseException: A randomly selected built-in exception.
	"""
	base_exception_group = getattr(builtins, "BaseExceptionGroup", None)
	excluded = (base_exception_group, Warning) if base_exception_group is not None else (Warning,)
	exceptions = [
		exception
		for exception in builtins.__dict__.values()
		if isinstance(exception, type) and issubclass(exception, BaseException) and not issubclass(exception, excluded)
	]

	if not want_die:
		if random.random() > 0.5:
			return True

	raise random.choice(exceptions)
