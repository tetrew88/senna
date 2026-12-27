"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedSaveProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveProcessMonitor
    target = ProcessMonitorTarget()
