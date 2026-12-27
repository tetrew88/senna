"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorInitialized
    target = NetworkMonitorTarget()
