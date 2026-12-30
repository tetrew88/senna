"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedInitializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
