"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorDeserialized
    target = NetworkMonitorTarget()
