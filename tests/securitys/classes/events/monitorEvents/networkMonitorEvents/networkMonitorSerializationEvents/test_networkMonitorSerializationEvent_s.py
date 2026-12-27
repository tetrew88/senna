"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorSerializationEvent
    target = NetworkMonitorTarget()
