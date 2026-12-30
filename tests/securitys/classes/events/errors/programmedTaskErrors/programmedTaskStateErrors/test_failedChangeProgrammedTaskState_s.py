"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedChangeProgrammedTaskState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProgrammedTaskState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProgrammedTaskState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProgrammedTaskState
    target = ProgrammedTaskTarget()
