"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteActiveError
    target = NoteTarget()
