"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteEvent
    target = NoteTarget()
