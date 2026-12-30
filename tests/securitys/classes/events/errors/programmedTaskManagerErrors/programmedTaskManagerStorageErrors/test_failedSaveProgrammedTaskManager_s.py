"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedSaveProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
