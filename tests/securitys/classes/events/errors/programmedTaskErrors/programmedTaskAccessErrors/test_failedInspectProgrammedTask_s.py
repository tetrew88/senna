"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.failedInspectProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProgrammedTask
    target = ProgrammedTaskTarget()
