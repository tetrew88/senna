"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkClientIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkClientIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkClientIdentity
    target = NetworkClientTarget()
