"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedUnlockProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
