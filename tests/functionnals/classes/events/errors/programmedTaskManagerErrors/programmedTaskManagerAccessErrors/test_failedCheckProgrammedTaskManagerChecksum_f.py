"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.failedCheckProgrammedTaskManagerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskManagerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskManagerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskManagerChecksum
    target = ProgrammedTaskManagerTarget()
