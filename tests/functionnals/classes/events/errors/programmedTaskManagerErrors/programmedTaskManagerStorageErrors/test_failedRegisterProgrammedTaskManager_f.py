"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedRegisterProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
