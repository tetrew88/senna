"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedLockNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockNote
    target = NoteTarget()
