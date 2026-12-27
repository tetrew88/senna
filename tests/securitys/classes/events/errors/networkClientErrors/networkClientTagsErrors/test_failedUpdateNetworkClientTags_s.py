"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedUpdateNetworkClientTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkClientTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkClientTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkClientTags
    target = NetworkClientTarget()
