"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteAccessEvent
    target = NoteTarget()
