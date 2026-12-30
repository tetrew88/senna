"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedDisableProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
