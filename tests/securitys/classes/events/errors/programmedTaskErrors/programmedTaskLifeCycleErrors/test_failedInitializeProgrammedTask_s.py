"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedInitializeProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProgrammedTask
    target = ProgrammedTaskTarget()
