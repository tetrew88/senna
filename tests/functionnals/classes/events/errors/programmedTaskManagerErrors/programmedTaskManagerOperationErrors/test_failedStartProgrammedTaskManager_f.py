"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.failedStartProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
