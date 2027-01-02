"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedUnlockNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockNote
    target = NoteTarget()
