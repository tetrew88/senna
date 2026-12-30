"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedCreateProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProgrammedTask
    target = ProgrammedTaskTarget()
