"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteLoaded
    target = NoteTarget()
