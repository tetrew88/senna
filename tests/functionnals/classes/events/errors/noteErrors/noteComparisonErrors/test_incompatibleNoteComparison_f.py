"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.incompatibleNoteComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleNoteComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleNoteComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleNoteComparison
    target = NoteTarget()
