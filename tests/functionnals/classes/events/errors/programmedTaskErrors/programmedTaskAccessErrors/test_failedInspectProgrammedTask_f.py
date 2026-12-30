"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.failedInspectProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectProgrammedTask
    target = ProgrammedTaskTarget()
