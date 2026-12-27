"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorInspected
    target = NetworkMonitorTarget()
