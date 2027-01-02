"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedSaveNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveNote
    target = NoteTarget()
