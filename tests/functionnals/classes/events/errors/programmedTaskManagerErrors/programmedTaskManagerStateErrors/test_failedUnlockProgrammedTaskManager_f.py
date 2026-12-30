"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedUnlockProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
