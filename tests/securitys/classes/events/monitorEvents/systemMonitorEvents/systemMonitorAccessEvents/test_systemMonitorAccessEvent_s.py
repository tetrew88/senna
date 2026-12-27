"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorAccessEvent
    target = SystemMonitorTarget()
