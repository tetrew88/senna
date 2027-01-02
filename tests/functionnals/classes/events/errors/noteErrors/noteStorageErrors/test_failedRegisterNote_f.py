"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedRegisterNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterNote
    target = NoteTarget()
