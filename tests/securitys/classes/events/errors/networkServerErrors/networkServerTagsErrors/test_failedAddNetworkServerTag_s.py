"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedAddNetworkServerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddNetworkServerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddNetworkServerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddNetworkServerTag
    target = NetworkServerTarget()
