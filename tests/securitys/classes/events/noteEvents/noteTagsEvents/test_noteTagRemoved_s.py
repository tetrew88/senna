"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteTagRemoved
    target = NoteTarget()
