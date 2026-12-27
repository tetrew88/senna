"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorSerialized
    target = NetworkMonitorTarget()
