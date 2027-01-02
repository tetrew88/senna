"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteStateEvent
    target = NoteTarget()
