"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.failedStartProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
