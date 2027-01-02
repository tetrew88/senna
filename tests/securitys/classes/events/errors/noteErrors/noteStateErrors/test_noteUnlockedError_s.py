"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteUnlockedError
    target = NoteTarget()
