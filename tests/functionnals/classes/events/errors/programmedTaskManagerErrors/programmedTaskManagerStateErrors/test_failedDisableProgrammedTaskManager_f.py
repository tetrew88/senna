"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedDisableProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
