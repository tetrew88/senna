"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedCheckNoteConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNoteConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNoteConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNoteConformity
    target = NoteTarget()
