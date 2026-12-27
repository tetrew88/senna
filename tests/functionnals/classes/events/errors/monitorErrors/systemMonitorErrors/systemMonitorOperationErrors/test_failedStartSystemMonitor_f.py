"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedStartSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartSystemMonitor
    target = SystemMonitorTarget()
