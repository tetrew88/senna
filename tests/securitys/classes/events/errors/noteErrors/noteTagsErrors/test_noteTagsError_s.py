"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.noteTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteTagsError
    target = NoteTarget()
