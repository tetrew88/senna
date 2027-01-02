"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedLockNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockNote
    target = NoteTarget()
