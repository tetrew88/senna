"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedDisableProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
