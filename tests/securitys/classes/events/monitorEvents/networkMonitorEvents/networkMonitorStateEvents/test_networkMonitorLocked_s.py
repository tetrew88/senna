"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorLocked
    target = NetworkMonitorTarget()
