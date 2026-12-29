"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedSaveApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveApplicationMonitor
    target = ApplicationMonitorTarget()
