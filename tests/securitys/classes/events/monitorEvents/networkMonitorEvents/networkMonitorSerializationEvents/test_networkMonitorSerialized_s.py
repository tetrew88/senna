"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorSerialized
    target = NetworkMonitorTarget()
