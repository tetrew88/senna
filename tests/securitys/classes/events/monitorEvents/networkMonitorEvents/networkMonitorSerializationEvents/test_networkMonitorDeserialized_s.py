"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorDeserialized
    target = NetworkMonitorTarget()
