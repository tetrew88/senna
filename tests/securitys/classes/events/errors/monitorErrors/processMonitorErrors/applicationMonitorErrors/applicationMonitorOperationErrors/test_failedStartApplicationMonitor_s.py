"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedStartApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartApplicationMonitor
    target = ApplicationMonitorTarget()
