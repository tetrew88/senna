"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedStopModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopModMonitor
    target = ModMonitorTarget()
