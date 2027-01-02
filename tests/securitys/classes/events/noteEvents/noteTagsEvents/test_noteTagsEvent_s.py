"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteTagsEvent
    target = NoteTarget()
