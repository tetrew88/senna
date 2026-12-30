"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedInitializeProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProgrammedTask
    target = ProgrammedTaskTarget()
