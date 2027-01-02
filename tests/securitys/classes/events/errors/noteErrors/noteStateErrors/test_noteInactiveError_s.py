"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteInactiveError
    target = NoteTarget()
