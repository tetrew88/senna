"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteSerializationEvents.noteSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteSerializationEvent
    target = NoteTarget()
