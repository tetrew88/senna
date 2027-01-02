"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedUnregisterNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterNote
    target = NoteTarget()
