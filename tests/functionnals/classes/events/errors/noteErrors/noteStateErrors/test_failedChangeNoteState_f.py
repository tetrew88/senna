"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedChangeNoteState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNoteState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNoteState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNoteState
    target = NoteTarget()
