"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedUnlockProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
