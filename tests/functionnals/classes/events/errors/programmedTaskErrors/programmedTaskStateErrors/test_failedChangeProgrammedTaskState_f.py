"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedChangeProgrammedTaskState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProgrammedTaskState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProgrammedTaskState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProgrammedTaskState
    target = ProgrammedTaskTarget()
