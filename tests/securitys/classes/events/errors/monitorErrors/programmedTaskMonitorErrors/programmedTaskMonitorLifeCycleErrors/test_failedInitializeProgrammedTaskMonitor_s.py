"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedInitializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
