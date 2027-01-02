"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteUnlocked
    target = NoteTarget()
