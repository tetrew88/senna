"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteStorageEvent
    target = NoteTarget()
