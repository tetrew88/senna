"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteEqualityChecked
    target = NoteTarget()
