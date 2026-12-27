"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorLifeCycleEvent
    target = NetworkMonitorTarget()
