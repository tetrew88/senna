"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedInitializeNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeNote
    target = NoteTarget()
