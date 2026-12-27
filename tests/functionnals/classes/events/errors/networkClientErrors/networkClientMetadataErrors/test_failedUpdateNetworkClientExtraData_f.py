"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkClientExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkClientExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkClientExtraData
    target = NetworkClientTarget()
