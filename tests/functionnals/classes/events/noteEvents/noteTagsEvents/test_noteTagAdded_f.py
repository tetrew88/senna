"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteTagAdded
    target = NoteTarget()
