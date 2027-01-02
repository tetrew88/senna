"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteEqualityChecked
    target = NoteTarget()
