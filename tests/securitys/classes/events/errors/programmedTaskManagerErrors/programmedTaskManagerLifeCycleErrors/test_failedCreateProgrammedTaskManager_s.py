"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedCreateProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
