"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedCloneNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneNote
    target = NoteTarget()
