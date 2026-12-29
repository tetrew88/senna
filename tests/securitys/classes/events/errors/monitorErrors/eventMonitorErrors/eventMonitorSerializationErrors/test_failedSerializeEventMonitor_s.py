"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.failedSerializeEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeEventMonitor
    target = EventMonitorTarget()
