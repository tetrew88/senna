"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteLockedError
    target = NoteTarget()
