"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkServerSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkServerSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkServerSourceName
    target = NetworkServerTarget()
