"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.invalidNetworkMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidNetworkMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidNetworkMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidNetworkMonitorChecksum
    target = NetworkMonitorTarget()
