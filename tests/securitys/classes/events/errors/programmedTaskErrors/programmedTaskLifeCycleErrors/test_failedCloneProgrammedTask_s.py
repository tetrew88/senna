"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedCloneProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProgrammedTask
    target = ProgrammedTaskTarget()
