"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedActivateProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
