"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorUnregistered
    target = NetworkMonitorTarget()
