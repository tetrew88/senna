"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.failedCheckNoteEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNoteEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNoteEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNoteEquality
    target = NoteTarget()
