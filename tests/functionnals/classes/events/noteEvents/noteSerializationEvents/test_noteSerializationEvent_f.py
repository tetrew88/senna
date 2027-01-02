"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteSerializationEvents.noteSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteSerializationEvent
    target = NoteTarget()
