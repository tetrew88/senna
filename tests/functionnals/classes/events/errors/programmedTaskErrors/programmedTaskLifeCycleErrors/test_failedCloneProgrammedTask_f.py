"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedCloneProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneProgrammedTask
    target = ProgrammedTaskTarget()
