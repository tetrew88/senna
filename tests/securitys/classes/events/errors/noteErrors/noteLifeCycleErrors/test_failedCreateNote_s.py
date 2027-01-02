"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedCreateNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateNote
    target = NoteTarget()
