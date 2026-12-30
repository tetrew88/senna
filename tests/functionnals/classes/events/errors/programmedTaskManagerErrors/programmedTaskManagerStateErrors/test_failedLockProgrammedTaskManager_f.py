"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedLockProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
