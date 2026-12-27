"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkServerDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkServerDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkServerDescription
    target = NetworkServerTarget()
