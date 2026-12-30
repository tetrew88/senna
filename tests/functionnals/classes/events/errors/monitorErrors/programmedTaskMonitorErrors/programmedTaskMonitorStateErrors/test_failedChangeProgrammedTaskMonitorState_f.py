"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedChangeProgrammedTaskMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProgrammedTaskMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProgrammedTaskMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProgrammedTaskMonitorState
    target = ProgrammedTaskMonitorTarget()
