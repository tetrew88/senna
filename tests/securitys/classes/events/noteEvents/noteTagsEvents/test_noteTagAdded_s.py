"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteTagAdded
    target = NoteTarget()
