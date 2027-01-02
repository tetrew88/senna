"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteLifeCycleEvent
    target = NoteTarget()
