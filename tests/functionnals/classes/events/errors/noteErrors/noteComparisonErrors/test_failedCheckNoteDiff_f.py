"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.failedCheckNoteDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNoteDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNoteDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNoteDiff
    target = NoteTarget()
