"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.failedCheckNetworkServerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkServerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkServerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkServerChecksum
    target = NetworkServerTarget()
