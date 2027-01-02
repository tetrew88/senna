"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.incompatibleNoteComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleNoteComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleNoteComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleNoteComparison
    target = NoteTarget()
