"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkServerSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkServerSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkServerSourceName
    target = NetworkServerTarget()
