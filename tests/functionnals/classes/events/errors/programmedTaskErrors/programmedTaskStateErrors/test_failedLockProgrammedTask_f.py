"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedLockProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProgrammedTask
    target = ProgrammedTaskTarget()
