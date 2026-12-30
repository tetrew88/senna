"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedSaveProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
