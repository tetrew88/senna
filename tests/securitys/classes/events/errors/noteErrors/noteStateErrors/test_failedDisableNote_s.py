"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedDisableNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableNote
    target = NoteTarget()
