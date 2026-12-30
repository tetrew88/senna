"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedLoadProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
