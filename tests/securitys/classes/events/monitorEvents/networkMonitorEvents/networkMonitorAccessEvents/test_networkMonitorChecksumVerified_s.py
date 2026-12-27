"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorChecksumVerified
    target = NetworkMonitorTarget()
