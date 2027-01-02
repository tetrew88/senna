"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteUnlockedError
    target = NoteTarget()
