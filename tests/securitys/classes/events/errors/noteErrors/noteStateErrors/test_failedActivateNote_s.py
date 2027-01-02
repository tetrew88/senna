"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedActivateNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateNote
    target = NoteTarget()
