"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.failedDeserializeSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeSystemMonitor
    target = SystemMonitorTarget()
