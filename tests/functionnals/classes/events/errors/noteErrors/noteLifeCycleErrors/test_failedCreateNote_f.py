"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedCreateNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateNote
    target = NoteTarget()
