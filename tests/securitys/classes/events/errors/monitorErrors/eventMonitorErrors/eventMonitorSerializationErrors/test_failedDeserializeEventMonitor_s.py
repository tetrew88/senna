"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.failedDeserializeEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeEventMonitor
    target = EventMonitorTarget()
