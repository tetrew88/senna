"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteError
    target = NoteTarget()
