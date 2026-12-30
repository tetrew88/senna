"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedSaveProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
