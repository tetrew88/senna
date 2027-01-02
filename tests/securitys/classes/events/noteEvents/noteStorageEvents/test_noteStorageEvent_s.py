"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteStorageEvent
    target = NoteTarget()
