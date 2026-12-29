"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedUnregisterModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterModMonitor
    target = ModMonitorTarget()
