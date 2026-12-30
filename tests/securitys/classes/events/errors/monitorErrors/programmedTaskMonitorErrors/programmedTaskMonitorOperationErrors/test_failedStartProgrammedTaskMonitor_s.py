"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedStartProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
