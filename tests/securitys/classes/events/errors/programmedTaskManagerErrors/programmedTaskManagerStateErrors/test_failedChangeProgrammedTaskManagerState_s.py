"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedChangeProgrammedTaskManagerState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProgrammedTaskManagerState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProgrammedTaskManagerState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProgrammedTaskManagerState
    target = ProgrammedTaskManagerTarget()
