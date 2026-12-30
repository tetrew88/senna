"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedUnregisterProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
