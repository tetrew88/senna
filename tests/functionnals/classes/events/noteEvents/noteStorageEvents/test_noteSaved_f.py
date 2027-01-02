"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteSaved
    target = NoteTarget()
