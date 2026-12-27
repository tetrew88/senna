"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkClientSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkClientSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkClientSourceName
    target = NetworkClientTarget()
