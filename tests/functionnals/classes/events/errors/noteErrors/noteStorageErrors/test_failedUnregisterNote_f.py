"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedUnregisterNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterNote
    target = NoteTarget()
