"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.failedInspectProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
