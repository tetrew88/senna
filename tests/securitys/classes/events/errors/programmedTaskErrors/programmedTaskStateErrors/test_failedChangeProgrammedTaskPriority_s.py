"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedChangeProgrammedTaskPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProgrammedTaskPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProgrammedTaskPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProgrammedTaskPriority
    target = ProgrammedTaskTarget()
