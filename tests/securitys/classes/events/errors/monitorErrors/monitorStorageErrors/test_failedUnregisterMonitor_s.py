"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedUnregisterMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterMonitor
    target = MonitorTarget()
