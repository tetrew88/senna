"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedInitializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
