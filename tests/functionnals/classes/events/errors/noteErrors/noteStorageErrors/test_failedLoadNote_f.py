"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStorageErrors.failedLoadNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadNote
    target = NoteTarget()
