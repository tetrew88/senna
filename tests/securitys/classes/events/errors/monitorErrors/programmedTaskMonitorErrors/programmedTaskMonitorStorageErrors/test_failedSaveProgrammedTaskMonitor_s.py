"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedSaveProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
