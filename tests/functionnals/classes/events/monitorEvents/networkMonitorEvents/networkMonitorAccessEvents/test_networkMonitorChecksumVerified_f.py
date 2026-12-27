"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorChecksumVerified
    target = NetworkMonitorTarget()
