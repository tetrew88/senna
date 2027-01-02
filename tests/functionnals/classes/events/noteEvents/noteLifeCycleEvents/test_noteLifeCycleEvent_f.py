"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteLifeCycleEvent
    target = NoteTarget()
