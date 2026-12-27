"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.failedSerializeSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeSystemMonitor
    target = SystemMonitorTarget()
