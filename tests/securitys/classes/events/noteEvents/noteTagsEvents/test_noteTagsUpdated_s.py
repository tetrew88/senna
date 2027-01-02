"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteTagsUpdated
    target = NoteTarget()
