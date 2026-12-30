"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedLoadProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
