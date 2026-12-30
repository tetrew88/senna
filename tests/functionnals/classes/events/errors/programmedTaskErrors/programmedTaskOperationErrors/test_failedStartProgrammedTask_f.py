"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.failedStartProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartProgrammedTask
    target = ProgrammedTaskTarget()
