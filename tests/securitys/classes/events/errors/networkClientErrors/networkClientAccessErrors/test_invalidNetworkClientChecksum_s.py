"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.invalidNetworkClientChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidNetworkClientChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidNetworkClientChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidNetworkClientChecksum
    target = NetworkClientTarget()
