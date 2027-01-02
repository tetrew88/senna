"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.noteStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteStorageError
    target = NoteTarget()
