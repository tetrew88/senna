"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedUpdateProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTask
    target = ProgrammedTaskTarget()
