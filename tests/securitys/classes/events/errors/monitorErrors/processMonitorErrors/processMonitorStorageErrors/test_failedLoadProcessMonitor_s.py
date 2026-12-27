"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedLoadProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadProcessMonitor
    target = ProcessMonitorTarget()
