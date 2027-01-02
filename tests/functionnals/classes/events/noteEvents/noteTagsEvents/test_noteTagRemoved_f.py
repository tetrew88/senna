"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteTagRemoved
    target = NoteTarget()
