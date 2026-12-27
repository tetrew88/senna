"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.invalidNetworkServerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidNetworkServerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidNetworkServerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidNetworkServerChecksum
    target = NetworkServerTarget()
