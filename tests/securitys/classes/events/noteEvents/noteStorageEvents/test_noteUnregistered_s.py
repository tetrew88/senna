"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteUnregistered
    target = NoteTarget()
