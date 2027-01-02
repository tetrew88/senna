"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteTagsEvents.noteTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteTagsUpdated
    target = NoteTarget()
