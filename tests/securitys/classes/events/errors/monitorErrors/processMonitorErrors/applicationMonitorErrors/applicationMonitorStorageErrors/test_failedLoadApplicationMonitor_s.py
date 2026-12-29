"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedLoadApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadApplicationMonitor
    target = ApplicationMonitorTarget()
