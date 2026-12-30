"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedDisableProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProgrammedTask
    target = ProgrammedTaskTarget()
