"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteAccessEvent
    target = NoteTarget()
