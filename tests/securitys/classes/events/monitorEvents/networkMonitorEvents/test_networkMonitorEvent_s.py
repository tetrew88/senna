"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorEvent
    target = NetworkMonitorTarget()
