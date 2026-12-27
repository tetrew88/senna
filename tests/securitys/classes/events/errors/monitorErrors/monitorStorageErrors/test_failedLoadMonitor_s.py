"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedLoadMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadMonitor
    target = MonitorTarget()
