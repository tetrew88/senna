"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedUpdateProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTask
    target = ProgrammedTaskTarget()
