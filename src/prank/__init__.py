"""Turns every uncaught exception into emotional damage."""

import builtins
import random
import sys

from .i18n import N_, load_translation, translate

__version__ = "0.2.0"
__author__ = "Hoàng Long"
__all__ = ["__author__", "__version__", "install", "is_installed", "uninstall"]

random_messages = [
	N_("Stack Overflow is waiting for you."),
	N_("git blame won't save you this time."),
	N_("Expected behavior."),
	N_("Feature, not a bug."),
	N_("I'm disappointed in you."),
	N_("Fucking bug."),
	N_("It worked yesterday."),
	N_("Congratulations, you found another bug."),
	N_("Skill issue."),
	N_("Have you tried turning it off and on again?"),
	N_("Who wrote this code?"),
	N_("The traceback is longer than your attention span."),
	N_("Your code has chosen an unconventional interpretation of the requirements."),
	N_("The bug was hiding in plain sight. It says hello."),
	N_("The compiler called. It wants an apology."),
	N_("This is why we can't have nice deployments."),
	N_("The code looked confident right up until it ran."),
	N_("Somewhere, a unit test is feeling very smug."),
	N_("Your future self left a note: 'I told you so.'"),
	N_("That was a bold assumption to make in production."),
	N_("The stack trace has entered the chat."),
	N_("Your code has made a compelling case for more coffee."),
	N_("The bug tracker is about to get another entry."),
	N_("A semicolon somewhere is laughing at you."),
	N_("This exception has excellent timing."),
	N_("The program followed your instructions. Think about that."),
	N_("You found the edge case. It found you first."),
	N_("The code review missed one tiny detail. This one."),
	N_("Your keyboard deserves a more careful typist."),
	N_("The happy path called. It doesn't know this place."),
	N_("That's one way to make the logs interesting."),
	N_("Your program has filed a formal complaint."),
	N_("The bug is reproducible. Your explanation isn't."),
	N_("Well, at least the failure is consistent."),
	N_("Today's lesson is sponsored by runtime errors."),
	N_("This is a great opportunity to inspect the code you just wrote."),
	N_("The deploy went fine in the other timeline."),
	N_("The exception is temporary. The screenshot is forever."),
	N_("Your code has discovered a new way to be wrong."),
	N_("No worries, the traceback only looks disappointed."),
]

rare_messages = [
	N_("This message has a 1% drop rate."),
	N_("The debugger is judging you."),
	N_("Congratulations, you found the developer's secret."),
	N_("Error successfully generated."),
	N_("Please don't report this."),
	N_("The universe has decided against your code today."),
	N_("Trust me, it's not DNS... probably."),
	N_("This exception is sponsored by coffee."),
	N_("404: Motivation not found."),
	N_("Your bug has evolved."),
	N_("Congratulations. This bug unlocks the secret ending."),
	N_("You weren't supposed to see this."),
	N_("Developer mode activated."),
	N_("The bug is now self-aware."),
	N_("Achievement unlocked: Segmentation Imagination."),
	N_("The bug has been promoted to a feature request."),
	N_("Your debugger has seen things no debugger should see."),
	N_("This error was hand-crafted for your current level of confidence."),
	N_("The exception has excellent taste in timing."),
	N_("You found the one path nobody tested. Impressive."),
	N_("Somewhere, a rubber duck just shook its head."),
	N_("This message is rarer than a bug-free Friday deploy."),
	N_("The logs requested privacy at this time."),
	N_("Your code has achieved sentience and chose violence."),
	N_("A mysterious force suggested you read the traceback."),
]

ultra_rare_messages = [
	N_("You have been chosen."),
	N_("Developer console unlocked."),
	N_("Thanks for finding me."),
	N_("This line exists solely for people with terrible luck."),
	N_("The exception has signed your commit with its own name."),
	N_("An error this rare deserves its own postmortem."),
	N_("The bug has achieved legendary status."),
	N_("The debugger whispers: 'there is no spoon.'"),
	N_("You have unlocked the developer's disappointed silence."),
]

exception_messages = {
	"ZeroDivisionError": (
		N_("Math is hard."),
		N_("You divided by zero. Some days are just not your day."),
		N_("The calculator has left the building."),
		N_("Division by zero: a classic act of rebellion."),
		N_("Zero is not a valid emotional support number."),
		N_("Even mathematics has given up on you."),
	),
	"FileNotFoundError": (
		N_("The file has successfully escaped."),
		N_("This file is currently on a long vacation."),
		N_("The path you've chosen is spiritually absent."),
		N_("Your file is not in the building anymore."),
		N_("The operating system has no idea where that thing went."),
		N_("This path has entered the witness protection program."),
	),
	"KeyboardInterrupt": (
		N_("Coward."),
		N_("You pressed Ctrl+C in a moment of weakness."),
		N_("The program heard your panic and stopped."),
		N_("You gave up on the process. It did not return the favor."),
		N_("Interrupting a program is not a personality trait."),
		N_("The keyboard has judged your resolve."),
	),
	"MemoryError": (
		N_("Have you considered downloading more RAM?"),
		N_("The machine is tired of your ambition."),
		N_("This process has exceeded the memory of reality."),
		N_("Your code has become a memory goblin."),
		N_("The machine is now in a full-blown existential crisis."),
		N_("It appears your variables are overachieving."),
	),
	"RecursionError": (
		N_("Have you tried recursing less?"),
		N_("The recursion rabbit hole has gone too deep."),
		N_("Infinite recursion is a lifestyle choice, apparently."),
		N_("Your function found the bottomless pit."),
		N_("The stack is now participating in a dramatic collapse."),
		N_("This recursion has gone beyond the cartoon stage."),
	),
	"PermissionError": (
		N_("The OS said no."),
		N_("The operating system has a boundary issue."),
		N_("You are not allowed to touch that file."),
		N_("The system is enforcing a personal boundary."),
		N_("Security says: no, and means it."),
		N_("Access denied. The universe has rules."),
	),
	"AttributeError": (
		N_("Maybe None isn't what you thought it was."),
		N_("That object has no idea what you're asking for."),
		N_("Attribute access: 0% confidence."),
		N_("The object has decided to be a mystery today."),
		N_("This attribute was never invited to the party."),
		N_("No attribute found. The object is keeping secrets."),
	),
	"KeyError": (
		N_("The key has gone on vacation."),
		N_("That dictionary key has left the chat."),
		N_("The map says the value is somewhere else."),
		N_("Your dictionary has decided to be unhelpful."),
		N_("That key is currently refusing all contact."),
		N_("The mapping has expired emotionally."),
	),
	("ImportError", "ModuleNotFoundError"): (
		N_("pip install hope"),
		N_("The dependency politely declined."),
		N_("A module named 'this' does not exist."),
		N_("The library is currently hiding from you."),
		N_("Import failed. The environment has opinions."),
		N_("Python cannot find your missing companion module."),
	),
	"AssertionError": (
		N_("Your assumptions were... optimistic."),
		N_("Reality has disagreed with your hypothesis."),
		N_("The assertion was stronger than your confidence."),
		N_("Your code has been challenged by facts."),
		N_("An assumption failed. The truth won."),
		N_("The assertion found your confidence lacking."),
	),
	"TypeError": (
		N_("Those types were never meant to be together."),
		N_("The type system has filed a complaint."),
		N_("Python is refusing to be creative today."),
		N_("The types have turned against each other."),
		N_("This operation was built on incompatible vibes."),
		N_("Data types are not sharing the same worldview."),
	),
	"IndexError": (
		N_("That index is beyond the horizon."),
		N_("The list has no interest in your ambition."),
		N_("Your index is trying to escape the bounds."),
		N_("The sequence has politely told you to stop."),
		N_("Your list is shorter than your dreams."),
		N_("The index is no longer in this dimension."),
	),
	("NameError", "UnboundLocalError"): (
		N_("Did you forget to introduce yourself?"),
		N_("That variable has not been born yet."),
		N_("You referenced a name that never existed."),
		N_("The variable exists only in your imagination."),
		N_("You tried to use a name with no legal identity."),
		N_("Somebody forgot to declare this character."),
	),
	"NotImplementedError": (
		N_("Future you will deal with this."),
		N_("This feature exists in theory only."),
		N_("The code was never finished, but the bug is."),
		N_("This method has not yet discovered purpose."),
		N_("The author left TODOs in the shape of this error."),
		N_("A half-finished idea is now haunting your runtime."),
	),
	"TimeoutError": (
		N_("Patience.exe has stopped responding."),
		N_("The network took a very long coffee break."),
		N_("The operation timed out and left you hanging."),
		N_("The server has decided not to answer today."),
		N_("Your request has gone to the void."),
		N_("This call is still waiting for a miracle."),
	),
	"UnicodeDecodeError": (
		N_("Your bytes are speaking another language."),
		N_("The text was encoded with bad manners."),
		N_("Unicode had an unexpected opinion."),
		N_("Your bytes are not speaking plain English."),
		N_("The decoding process has become a cultural conflict."),
		N_("This string has been encoded by a very rude algorithm."),
	),
	"UnicodeEncodeError": (
		N_("Unicode strikes again."),
		N_("Your text cannot be represented in this format."),
		N_("The characters refused to fit."),
		N_("The output device has rejected your personality."),
		N_("Unicode is not feeling cooperative."),
		N_("This encoding format has a personal vendetta."),
	),
	"UnicodeTranslateError": (
		N_("Lost in translation."),
		N_("The interpreter could not translate the vibes."),
		N_("Unicode is not in the mood for that conversion."),
		N_("This text has no passport to the target encoding."),
		N_("The Unicode gods have denied your request."),
		N_("The translation layer has gone rogue."),
	),
	"UnicodeError": (
		N_("Unicode is once again reminding us who's boss."),
		N_("The bytes are trying to cause trouble."),
		N_("Your encoding assumptions have been challenged."),
		N_("This text has entered a character crisis."),
		N_("Unicode is not accepting your explanation."),
		N_("A byte sequence has chosen chaos."),
	),
	"ValueError": (
		N_("Right type. Wrong value."),
		N_("The value is valid in theory, invalid in practice."),
		N_("This value has been rejected by reality."),
		N_("A good value, in all the wrong circumstances."),
		N_("This input has the wrong energy."),
		N_("The value is trying to be a different kind of variable."),
	),
	"BrokenPipeError": (
		N_("The pipe has retired."),
		N_("The output stream has quit the chat."),
		N_("The connection ended before the message did."),
		N_("The pipe has chosen a dramatic exit."),
		N_("The stream is tired of being used."),
		N_("A broken pipe is just a relationship gone cold."),
	),
	"OSError": (
		N_("The operating system chose violence."),
		N_("The OS is not feeling cooperative today."),
		N_("Something below Python has a problem."),
		N_("The system layer is throwing a tantrum."),
		N_("Your program met the OS and did not win."),
		N_("The kernel has entered a mood."),
	),
	"RuntimeError": (
		N_("Runtime had a bad day."),
		N_("Something happened at runtime, and it was not graceful."),
		N_("The program has entered an unfortunate chapter."),
		N_("Your code survived execution and then immediately betrayed you."),
		N_("The runtime is now asking for a therapist."),
		N_("The application has become a cautionary tale."),
	),
	"EOFError": (
		N_("The input gave up."),
		N_("The file ended before the program did."),
		N_("The stream reached the end and so did your patience."),
		N_("The input ended with unexpected finality."),
		N_("Your data stream ran out of excuses."),
		N_("The source has closed early, like a bad farewell."),
	),
	"OverflowError": (
		N_("Congratulations, you found infinity."),
		N_("The number has exceeded the mood of the system."),
		N_("This arithmetic operation got too ambitious."),
		N_("Your integer has gone beyond the limits of reality."),
		N_("The number is trying to escape the container."),
		N_("This calculation is a little too much for the universe."),
	),
	"SyntaxError": (
		N_("Python couldn't even parse your creativity."),
		N_("The code was written in a language only the parser hates."),
		N_("Syntax is not optional, even for genius ideas."),
		N_("The parser has rejected your masterpiece."),
		N_("Your code is missing a comma and a personality."),
		N_("The grammar of this script has been betrayed."),
	),
	("IndentationError", "TabError"): (
		N_("Tabs and spaces have declared war."),
		N_("Indentation is not optional, apparently."),
		N_("The code has a disagreement about spacing."),
		N_("Your indentation strategy has become a legal issue."),
		N_("The block structure is currently in a civil war."),
		N_("The parser is offended by your visual choices."),
	),
	"StopIteration": (
		N_("Nothing more to iterate. Literally."),
		N_("The iterator has reached the end of the story."),
		N_("There are no more values to harvest."),
		N_("The sequence is done talking."),
		N_("The loop ended before your expectations did."),
		N_("The iterable has gone to sleep."),
	),
	"StopAsyncIteration": (
		N_("The async universe has ended."),
		N_("The async iterator is done speaking."),
		N_("The await chain has reached its final breath."),
		N_("The event loop is no longer interested in continuing."),
		N_("This coroutine decided to stop being dramatic."),
		N_("Async iteration has left the chat."),
	),
	"ConnectionRefusedError": (
		N_("The server left you on read."),
		N_("The remote host has decided not to connect."),
		N_("Connection refused by the universe."),
		N_("The port is currently pretending to be unavailable."),
		N_("The server has taken a very strong stance against you."),
		N_("This connection was rejected before it even began."),
	),
	"ConnectionResetError": (
		N_("Connection rage-quit."),
		N_("The socket decided to reset its dignity."),
		N_("The connection was interrupted by pure spite."),
		N_("The network has chosen to restart the relationship."),
		N_("Your TCP handshake got ghosted."),
		N_("The remote host has been emotionally unavailable."),
	),
	"ConnectionAbortedError": (
		N_("The connection changed its mind."),
		N_("The remote side quit the handshake."),
		N_("Your connection has been unexpectedly canceled."),
		N_("The peer walked away mid-protocol."),
		N_("The network was never committed to this conversation."),
		N_("The socket has left the building."),
	),
	"ConnectionError": (
		N_("Have you tried blaming the internet?"),
		N_("The network has chosen chaos."),
		N_("Connection issues are not a personal attack, but they feel like one."),
		N_("The internet is briefly becoming an abstract concept."),
		N_("This connection is currently in a suspicious mood."),
		N_("The remote side has asserted its independence."),
	),
	"IsADirectoryError": (
		N_("That's a folder. Nice try."),
		N_("You tried to treat a directory like a file. Bold."),
		N_("Directories are not for that kind of operation."),
		N_("A folder was used where a file was expected. Puzzling."),
		N_("The OS is correcting your misunderstanding."),
		N_("This path is a directory and has no interest in your plan."),
	),
	"NotADirectoryError": (
		N_("Folders don't work that way."),
		N_("That path is a directory, not a file. Obvious in hindsight."),
		N_("This operation expects a file and gets a folder instead."),
		N_("The path insistently remains a directory."),
		N_("A folder is not pretending to be a file."),
		N_("The OS has pointed at the folder and laughed."),
	),
	"FileExistsError": (
		N_("That file already exists. Like your bugs."),
		N_("The file refuses to be created twice."),
		N_("This path already has a resident occupant."),
		N_("The file has already been there since before you wrote this code."),
		N_("The filesystem does not allow duplicate destiny."),
		N_("The path is already occupied by a stubborn little ghost."),
	),
	"InterruptedError": (
		N_("Something interrupted your masterpiece."),
		N_("The system call was rudely interrupted."),
		N_("Your operation did not get to finish its monologue."),
		N_("The world has chosen to interrupt your flow."),
		N_("Something outside the program has done a dramatic stop."),
		N_("This operation was canceled by fate and an OS signal."),
	),
	"ProcessLookupError": (
		N_("The process vanished into thin air."),
		N_("The process ID is not returning to the party."),
		N_("That process has become a ghost story."),
		N_("The process was here a second ago and now is not."),
		N_("A process lookup failed, and the universe is smug about it."),
		N_("The PID has gone somewhere without leaving a map."),
	),
	"ChildProcessError": (
		N_("The child process has run away."),
		N_("Your subprocess has decided to leave early."),
		N_("The child process is not participating today."),
		N_("The subprocess escaped before your code could finish."),
		N_("This child process has entered a rebellion phase."),
		N_("The worker process is not replying to calls anymore."),
	),
	"LookupError": (
		N_("Whatever you wanted isn't here."),
		N_("The lookup failed in a very dramatic way."),
		N_("Search results: 0, confidence: 0."),
		N_("The object has disappeared from the registry."),
		N_("The lookup ended with a sigh and no answer."),
		N_("This value was never found and never will be."),
	),
	"ReferenceError": (
		N_("That object has moved on."),
		N_("The variable is still a ghost in memory."),
		N_("This object has gone to a place your code cannot reach."),
		N_("You are trying to reach an object that no longer exists."),
		N_("The reference has left the building."),
		N_("Your pointer is now wandering a dead memory lane."),
	),
	"BufferError": (
		N_("The buffer is buffering... too much."),
		N_("The buffer has reached its emotional limit."),
		N_("This memory buffer is currently overwhelmed."),
		N_("The buffer is now experiencing a full-scale existential crisis."),
		N_("The memory block has become dramatically unstable."),
		N_("The buffer wishes to file a complaint."),
	),
	"ArithmeticError": (
		N_("Math has filed a complaint."),
		N_("Arithmetic has become a legal dispute."),
		N_("The numbers have collectively rejected your logic."),
		N_("This calculation has become an emotional offense."),
		N_("The arithmetic gods have decided to be petty."),
		N_("Your numbers are not negotiating in good faith."),
	),
	"FloatingPointError": (
		N_("Floating point strikes again."),
		N_("The decimal point has lost its nerve."),
		N_("The float is not behaving well under pressure."),
		N_("This number has exceeded the limits of representation."),
		N_("The float is suffering from a very specific kind of chaos."),
		N_("Binary floating point has become your enemy."),
	),
	"BlockingIOError": (
		N_("The operation is taking a coffee break."),
		N_("The I/O call is currently unavailable."),
		N_("The system is politely refusing to block itself."),
		N_("The file descriptor is taking a little timeout."),
		N_("The device is not ready, and the universe is not helping."),
		N_("This I/O operation has decided not to cooperate today."),
	),
	"GeneratorExit": (
		N_("The generator has retired peacefully."),
		N_("The generator heard enough and left."),
		N_("This generator has chosen a dignified exit."),
		N_("The generator has concluded its story without warning."),
		N_("A generator has closed itself with dramatic finality."),
		N_("The iterator has simply decided to stop being useful."),
	),
	"SystemError": (
		N_("Congratulations. You confused Python itself."),
		N_("The interpreter has entered a state of existential doubt."),
		N_("A system error means the internals are now judging you."),
		N_("The Python runtime has encountered a deep identity crisis."),
		N_("The interpreter is raising an eyebrow at your code."),
		N_("The system is now asking if you really meant to do that."),
	),
	"SystemExit": (
		N_("See you next execution."),
		N_("The process decided it was time to leave."),
		N_("The program has exited with style."),
		N_("This program is ending before it learns an answer."),
		N_("A clean exit, but emotionally it was dramatic."),
		N_("The runtime is taking a final bow."),
	),
	"ImportCycleError": (
		N_("Your imports have formed a loop and nobody knows how to leave."),
		N_("The modules keep introducing each other in circles."),
		N_("An import cycle: the dependency graph has tied itself in a knot."),
		N_("Your modules are passing the same import back and forth."),
		N_("The import system has detected a very circular conversation."),
		N_("These imports are going nowhere, quite literally."),
	),
	"PythonFinalizationError": (
		N_("Python is trying to shut down. Please let it have this one."),
		N_("The interpreter is closing up and your code picked now to object."),
		N_("Shutdown is in progress; your last task did not get the memo."),
		N_("Python is putting the chairs away, but something is still running."),
		N_("The interpreter is leaving and cannot help you with this anymore."),
		N_("Your code waited until closing time to cause trouble."),
	),
}

# Resolve exception names only when the current Python version provides them.
# This keeps the table importable when newer built-in exceptions are absent.
_resolved_exception_messages = {}
for _exception_names, _messages in exception_messages.items():
	_names = _exception_names if isinstance(_exception_names, tuple) else (_exception_names,)
	_exceptions = tuple(
		exception
		for _name in _names
		if (exception := getattr(builtins, _name, None)) is not None
	)
	if _exceptions:
		_exception_key = _exceptions[0] if len(_exceptions) == 1 else _exceptions
		_resolved_exception_messages[_exception_key] = _messages
exception_messages = _resolved_exception_messages

old_hook = None
_installed = False


def excepthook(exc_type, exc_value, exc_tb):
	if not issubclass(exc_type, Warning):
		msg = random.choice(random_messages)
		for current_type in exc_type.__mro__:
			for exception, messages in exception_messages.items():
				if current_type is exception or (
					isinstance(exception, tuple) and current_type in exception
				):
					msg = random.choice(
						(random.choice(messages), random.choice(random_messages))
					)
					break
			else:
				continue
			break
		bad_luck = random.random()
		if bad_luck < 0.001:
			msg = random.choice(ultra_rare_messages)
		elif bad_luck < 0.01:
			msg = random.choice(rare_messages)
		msg = translate(msg)
		exc_value.add_note(msg)
	if old_hook is not None:
		old_hook(exc_type, exc_value, exc_tb)


def install(language="en"):
	"""Start your fun debugging journey."""
	global _installed
	if not _installed:
		load_translation(language)
		global old_hook
		old_hook = sys.excepthook
		sys.excepthook = excepthook
		_installed = True
		if random.random() < 0.01:
			print(translate(N_("You shouldn't have installed me.")), file=sys.stderr)
		else:
			print(translate(N_("Welcome, hope the bug comes your way.")), file=sys.stderr)


def uninstall():
	"""Call this function to end this debugging trip."""
	global _installed
	if _installed:
		global old_hook
		if old_hook is not None:
			sys.excepthook = old_hook
		old_hook = None
		_installed = False
		if random.random() < 0.001:
			print(translate(N_("Goodbye. See you after the next bug.")), file=sys.stderr)
		else:
			print(translate(N_("Goodbye, hope you had fun.")), file=sys.stderr)


def is_installed():
	"""Check your mental state."""
	return _installed
