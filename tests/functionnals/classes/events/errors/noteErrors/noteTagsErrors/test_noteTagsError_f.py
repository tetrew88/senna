"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.noteTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteTagsError
    target = NoteTarget()
