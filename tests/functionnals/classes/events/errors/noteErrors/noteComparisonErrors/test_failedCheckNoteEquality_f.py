"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.failedCheckNoteEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNoteEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNoteEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNoteEquality
    target = NoteTarget()
