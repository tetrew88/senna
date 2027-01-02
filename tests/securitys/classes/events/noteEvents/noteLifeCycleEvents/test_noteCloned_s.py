"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteCloned
    target = NoteTarget()
