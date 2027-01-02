"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteDiffChecked
    target = NoteTarget()
