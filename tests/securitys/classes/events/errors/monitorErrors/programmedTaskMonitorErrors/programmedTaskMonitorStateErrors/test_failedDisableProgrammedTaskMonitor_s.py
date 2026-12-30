"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedDisableProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
