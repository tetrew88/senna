"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.noteStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteStorageError
    target = NoteTarget()
