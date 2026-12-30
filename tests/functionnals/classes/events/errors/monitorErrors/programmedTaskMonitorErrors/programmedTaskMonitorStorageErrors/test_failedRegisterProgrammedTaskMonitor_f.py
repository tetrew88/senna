"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedRegisterProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
