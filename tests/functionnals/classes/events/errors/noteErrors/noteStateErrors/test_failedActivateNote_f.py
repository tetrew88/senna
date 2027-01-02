"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedActivateNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateNote
    target = NoteTarget()
