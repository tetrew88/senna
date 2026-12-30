"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedActivateProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
