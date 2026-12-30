"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedActivateProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateProgrammedTask
    target = ProgrammedTaskTarget()
