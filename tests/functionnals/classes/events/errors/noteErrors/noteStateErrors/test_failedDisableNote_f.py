"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedDisableNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableNote
    target = NoteTarget()
