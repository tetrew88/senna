"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.failedCheckNetworkClientChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkClientChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkClientChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkClientChecksum
    target = NetworkClientTarget()
