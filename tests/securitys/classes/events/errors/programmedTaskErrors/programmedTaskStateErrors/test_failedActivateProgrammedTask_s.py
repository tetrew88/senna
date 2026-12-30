"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedActivateProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProgrammedTask
    target = ProgrammedTaskTarget()
