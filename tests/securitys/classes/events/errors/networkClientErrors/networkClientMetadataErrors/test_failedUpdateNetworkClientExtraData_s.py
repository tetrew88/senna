"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkClientExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkClientExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkClientExtraData
    target = NetworkClientTarget()
