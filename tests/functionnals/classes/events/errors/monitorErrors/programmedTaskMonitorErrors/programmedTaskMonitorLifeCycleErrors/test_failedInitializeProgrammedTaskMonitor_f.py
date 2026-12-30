"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedInitializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
