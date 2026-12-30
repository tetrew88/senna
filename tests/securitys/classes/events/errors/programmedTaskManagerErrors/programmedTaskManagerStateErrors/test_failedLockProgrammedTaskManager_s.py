"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedLockProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
