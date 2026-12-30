"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.failedCheckProgrammedTaskManagerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskManagerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskManagerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskManagerChecksum
    target = ProgrammedTaskManagerTarget()
