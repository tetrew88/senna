"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorStorageEvent
    target = NetworkMonitorTarget()
