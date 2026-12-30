"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedUnlockProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProgrammedTask
    target = ProgrammedTaskTarget()
