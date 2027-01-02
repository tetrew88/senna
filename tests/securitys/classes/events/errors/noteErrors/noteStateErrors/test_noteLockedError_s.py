"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteLockedError
    target = NoteTarget()
