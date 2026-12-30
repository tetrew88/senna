"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedActivateProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
