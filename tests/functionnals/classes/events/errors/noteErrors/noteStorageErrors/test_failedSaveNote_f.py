"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedSaveNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveNote
    target = NoteTarget()
