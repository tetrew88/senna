"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteSaved
    target = NoteTarget()
