"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedInitializeNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeNote
    target = NoteTarget()
