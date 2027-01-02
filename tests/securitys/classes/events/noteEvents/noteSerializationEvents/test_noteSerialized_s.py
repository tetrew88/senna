"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteSerializationEvents.noteSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteSerialized
    target = NoteTarget()
