"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorUnlocked
    target = NetworkMonitorTarget()
