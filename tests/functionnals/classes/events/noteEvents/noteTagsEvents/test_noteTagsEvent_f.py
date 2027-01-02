"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteTagsEvent
    target = NoteTarget()
