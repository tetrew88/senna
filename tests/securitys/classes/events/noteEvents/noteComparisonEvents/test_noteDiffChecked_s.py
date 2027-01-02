"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteDiffChecked
    target = NoteTarget()
