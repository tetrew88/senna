"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedChangeProgrammedTaskManagerState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProgrammedTaskManagerState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProgrammedTaskManagerState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProgrammedTaskManagerState
    target = ProgrammedTaskManagerTarget()
