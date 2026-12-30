"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedLoadProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
