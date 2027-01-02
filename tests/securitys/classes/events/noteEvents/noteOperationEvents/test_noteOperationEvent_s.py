"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteOperationEvent
    target = NoteTarget()
