"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkClientDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkClientDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkClientDescription
    target = NetworkClientTarget()
