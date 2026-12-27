"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorCloned
    target = NetworkMonitorTarget()
