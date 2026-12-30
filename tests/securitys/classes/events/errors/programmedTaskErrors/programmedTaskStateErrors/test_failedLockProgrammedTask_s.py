"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedLockProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProgrammedTask
    target = ProgrammedTaskTarget()
