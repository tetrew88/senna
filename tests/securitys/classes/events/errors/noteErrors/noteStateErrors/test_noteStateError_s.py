"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteStateError
    target = NoteTarget()
