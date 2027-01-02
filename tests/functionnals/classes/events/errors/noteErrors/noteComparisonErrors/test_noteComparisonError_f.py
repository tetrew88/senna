"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.noteComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteComparisonError
    target = NoteTarget()
