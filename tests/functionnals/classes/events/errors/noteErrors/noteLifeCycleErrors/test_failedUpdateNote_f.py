"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedUpdateNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNote
    target = NoteTarget()
