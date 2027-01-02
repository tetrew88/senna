"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedChangeNoteState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNoteState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNoteState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNoteState
    target = NoteTarget()
