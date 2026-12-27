"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkServerIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkServerIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkServerIdentity
    target = NetworkServerTarget()
