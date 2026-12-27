"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkClientDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkClientDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkClientDescription
    target = NetworkClientTarget()
