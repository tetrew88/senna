"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.failedInspectProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
