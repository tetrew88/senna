"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedDisableProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProgrammedTask
    target = ProgrammedTaskTarget()
