"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedCloneProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
