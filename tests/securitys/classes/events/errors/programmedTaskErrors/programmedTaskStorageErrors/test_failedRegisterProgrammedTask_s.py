"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedRegisterProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterProgrammedTask
    target = ProgrammedTaskTarget()
