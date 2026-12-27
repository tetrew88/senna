"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorOperationEvent
    target = NetworkMonitorTarget()
