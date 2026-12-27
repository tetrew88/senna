"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorSerializationEvents.networkMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorSerializationEvent
    target = NetworkMonitorTarget()
