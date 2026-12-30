"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedUpdateProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
