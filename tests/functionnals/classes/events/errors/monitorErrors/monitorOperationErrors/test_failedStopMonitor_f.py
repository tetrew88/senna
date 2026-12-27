"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedStopMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopMonitor
    target = MonitorTarget()
