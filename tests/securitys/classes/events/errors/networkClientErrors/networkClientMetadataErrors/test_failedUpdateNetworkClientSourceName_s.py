"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkClientSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkClientSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkClientSourceName
    target = NetworkClientTarget()
