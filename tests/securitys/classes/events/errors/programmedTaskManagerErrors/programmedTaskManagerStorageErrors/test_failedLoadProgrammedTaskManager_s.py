"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedLoadProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
