"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorSaved
    target = NetworkMonitorTarget()
