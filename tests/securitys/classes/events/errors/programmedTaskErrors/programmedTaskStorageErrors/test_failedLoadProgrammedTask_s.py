"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedLoadProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadProgrammedTask
    target = ProgrammedTaskTarget()
