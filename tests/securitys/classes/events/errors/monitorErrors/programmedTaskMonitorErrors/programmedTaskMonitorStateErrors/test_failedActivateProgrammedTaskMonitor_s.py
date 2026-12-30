"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedActivateProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
