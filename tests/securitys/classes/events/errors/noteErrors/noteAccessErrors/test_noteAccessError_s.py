"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.noteAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteAccessError
    target = NoteTarget()
