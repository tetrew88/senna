"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.failedStopProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
