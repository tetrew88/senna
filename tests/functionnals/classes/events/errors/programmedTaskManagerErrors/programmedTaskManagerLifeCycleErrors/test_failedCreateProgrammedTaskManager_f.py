"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedCreateProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
