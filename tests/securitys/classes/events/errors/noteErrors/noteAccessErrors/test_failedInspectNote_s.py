"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.failedInspectNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectNote
    target = NoteTarget()
