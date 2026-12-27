"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedUpdateNetworkServerTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkServerTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkServerTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkServerTags
    target = NetworkServerTarget()
