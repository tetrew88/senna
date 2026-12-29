"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedLoadModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadModMonitor
    target = ModMonitorTarget()
