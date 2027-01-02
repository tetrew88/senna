"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.failedCheckNoteDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNoteDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNoteDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNoteDiff
    target = NoteTarget()
