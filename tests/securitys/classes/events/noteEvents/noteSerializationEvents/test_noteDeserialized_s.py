"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteSerializationEvents.noteDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteDeserialized
    target = NoteTarget()
