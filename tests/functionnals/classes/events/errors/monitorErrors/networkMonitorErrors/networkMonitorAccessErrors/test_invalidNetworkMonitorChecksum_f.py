"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.invalidNetworkMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidNetworkMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidNetworkMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidNetworkMonitorChecksum
    target = NetworkMonitorTarget()
