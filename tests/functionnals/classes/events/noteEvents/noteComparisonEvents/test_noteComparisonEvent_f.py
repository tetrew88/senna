"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteComparisonEvent
    target = NoteTarget()
