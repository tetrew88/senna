"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.failedStartProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartProgrammedTask
    target = ProgrammedTaskTarget()
