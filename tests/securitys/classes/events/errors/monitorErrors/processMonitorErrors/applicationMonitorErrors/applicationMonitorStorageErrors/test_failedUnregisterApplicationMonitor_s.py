"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedUnregisterApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterApplicationMonitor
    target = ApplicationMonitorTarget()
