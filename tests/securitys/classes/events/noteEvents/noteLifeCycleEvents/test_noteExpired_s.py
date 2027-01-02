"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteExpired
    target = NoteTarget()
