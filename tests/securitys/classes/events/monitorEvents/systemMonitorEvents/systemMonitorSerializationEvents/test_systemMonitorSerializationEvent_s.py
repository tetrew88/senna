"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorSerializationEvents.systemMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorSerializationEvent
    target = SystemMonitorTarget()
