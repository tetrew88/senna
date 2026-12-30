"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedLockProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
