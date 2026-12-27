"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkServerDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkServerDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkServerDescription
    target = NetworkServerTarget()
