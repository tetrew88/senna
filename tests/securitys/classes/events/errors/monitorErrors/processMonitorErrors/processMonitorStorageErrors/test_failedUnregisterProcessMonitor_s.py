"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedUnregisterProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterProcessMonitor
    target = ProcessMonitorTarget()
