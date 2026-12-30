"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedChangeProgrammedTaskMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProgrammedTaskMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProgrammedTaskMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProgrammedTaskMonitorState
    target = ProgrammedTaskMonitorTarget()
