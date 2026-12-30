"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.failedStartProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
