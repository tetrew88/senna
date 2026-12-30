"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedLoadProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadProgrammedTask
    target = ProgrammedTaskTarget()
