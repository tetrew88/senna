"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteComparisonEvents.noteComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteComparisonEvent
    target = NoteTarget()
