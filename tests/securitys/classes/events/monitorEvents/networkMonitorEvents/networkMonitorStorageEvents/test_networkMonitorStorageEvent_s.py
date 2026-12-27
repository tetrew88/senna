"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorStorageEvent
    target = NetworkMonitorTarget()
