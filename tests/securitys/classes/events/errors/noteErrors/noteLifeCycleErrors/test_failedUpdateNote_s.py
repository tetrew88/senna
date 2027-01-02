"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedUpdateNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNote
    target = NoteTarget()
