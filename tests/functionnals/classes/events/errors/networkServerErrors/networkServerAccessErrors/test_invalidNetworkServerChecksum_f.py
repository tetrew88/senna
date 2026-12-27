"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.invalidNetworkServerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidNetworkServerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidNetworkServerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidNetworkServerChecksum
    target = NetworkServerTarget()
