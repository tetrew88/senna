"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.failedStopProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
