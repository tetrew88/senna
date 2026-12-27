"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorAccessEvent
    target = NetworkMonitorTarget()
