"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedLoadNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadNote
    target = NoteTarget()
