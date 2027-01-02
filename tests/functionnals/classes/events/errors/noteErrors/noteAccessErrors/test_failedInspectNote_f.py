"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.failedInspectNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectNote
    target = NoteTarget()
