"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkClientIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkClientIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkClientIdentity
    target = NetworkClientTarget()
