"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedUnlockNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockNote
    target = NoteTarget()
