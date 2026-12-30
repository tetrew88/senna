"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedUnlockProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
