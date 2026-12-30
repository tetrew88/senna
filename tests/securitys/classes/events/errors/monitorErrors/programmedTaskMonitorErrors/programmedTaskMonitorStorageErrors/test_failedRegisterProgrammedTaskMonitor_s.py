"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedRegisterProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
