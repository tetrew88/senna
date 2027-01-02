"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.noteComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteComparisonError
    target = NoteTarget()
