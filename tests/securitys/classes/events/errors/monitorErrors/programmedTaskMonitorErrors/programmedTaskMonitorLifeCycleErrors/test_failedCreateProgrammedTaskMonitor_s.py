"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedCreateProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
