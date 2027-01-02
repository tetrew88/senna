"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedRegisterNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterNote
    target = NoteTarget()
