"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedStopApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopApplicationMonitor
    target = ApplicationMonitorTarget()
