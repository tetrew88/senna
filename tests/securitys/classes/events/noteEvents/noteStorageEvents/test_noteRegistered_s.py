"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteRegistered
    target = NoteTarget()
