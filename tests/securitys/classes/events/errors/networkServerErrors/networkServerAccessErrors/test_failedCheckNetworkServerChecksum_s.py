"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.failedCheckNetworkServerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkServerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkServerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkServerChecksum
    target = NetworkServerTarget()
