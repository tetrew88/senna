"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedUnregisterProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
