"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedCheckNoteConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNoteConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNoteConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNoteConformity
    target = NoteTarget()
