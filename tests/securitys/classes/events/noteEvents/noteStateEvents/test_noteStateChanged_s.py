"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteStateChanged
    target = NoteTarget()
