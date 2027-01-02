"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteUnlocked
    target = NoteTarget()
