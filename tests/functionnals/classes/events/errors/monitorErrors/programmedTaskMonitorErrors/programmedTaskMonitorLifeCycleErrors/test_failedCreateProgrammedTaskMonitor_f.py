"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedCreateProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
