"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedUnregisterProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
