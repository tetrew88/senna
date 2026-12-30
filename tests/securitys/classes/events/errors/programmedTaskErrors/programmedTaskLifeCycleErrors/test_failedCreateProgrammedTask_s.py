"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedCreateProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateProgrammedTask
    target = ProgrammedTaskTarget()
