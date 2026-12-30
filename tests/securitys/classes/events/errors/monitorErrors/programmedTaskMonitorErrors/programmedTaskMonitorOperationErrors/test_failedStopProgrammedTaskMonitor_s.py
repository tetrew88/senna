"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedStopProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
