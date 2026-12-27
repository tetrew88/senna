"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedRemoveNetworkServerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveNetworkServerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveNetworkServerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveNetworkServerTag
    target = NetworkServerTarget()
