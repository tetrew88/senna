"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkServerIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkServerIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkServerIdentity
    target = NetworkServerTarget()
