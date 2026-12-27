"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.failedCheckNetworkClientChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkClientChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkClientChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkClientChecksum
    target = NetworkClientTarget()
