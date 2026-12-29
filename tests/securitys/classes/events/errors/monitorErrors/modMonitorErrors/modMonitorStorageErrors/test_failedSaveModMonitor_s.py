"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedSaveModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveModMonitor
    target = ModMonitorTarget()
