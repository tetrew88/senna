"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteInitialized
    target = NoteTarget()
