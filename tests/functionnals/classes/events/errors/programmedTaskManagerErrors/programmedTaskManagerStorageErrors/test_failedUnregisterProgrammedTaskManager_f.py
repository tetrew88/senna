"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedUnregisterProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
