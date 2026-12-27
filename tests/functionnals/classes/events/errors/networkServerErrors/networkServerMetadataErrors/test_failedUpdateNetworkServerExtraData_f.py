"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkServerExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkServerExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkServerExtraData
    target = NetworkServerTarget()
