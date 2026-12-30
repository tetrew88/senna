"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedRegisterProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterProgrammedTask
    target = ProgrammedTaskTarget()
