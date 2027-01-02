"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedCloneNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneNote
    target = NoteTarget()
