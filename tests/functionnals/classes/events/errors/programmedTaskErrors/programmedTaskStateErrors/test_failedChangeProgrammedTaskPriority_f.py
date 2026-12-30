"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedChangeProgrammedTaskPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProgrammedTaskPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProgrammedTaskPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProgrammedTaskPriority
    target = ProgrammedTaskTarget()
