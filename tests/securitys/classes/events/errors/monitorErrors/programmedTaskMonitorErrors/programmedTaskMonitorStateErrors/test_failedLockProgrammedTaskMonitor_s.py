"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedLockProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
