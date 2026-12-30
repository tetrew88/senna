"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.failedInspectProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
