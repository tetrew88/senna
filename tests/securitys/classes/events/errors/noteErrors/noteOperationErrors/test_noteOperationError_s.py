"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteOperationErrors.noteOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteOperationError
    target = NoteTarget()
