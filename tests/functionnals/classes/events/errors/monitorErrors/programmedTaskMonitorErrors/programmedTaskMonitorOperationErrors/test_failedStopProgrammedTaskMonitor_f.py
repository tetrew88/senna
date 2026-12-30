"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedStopProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
