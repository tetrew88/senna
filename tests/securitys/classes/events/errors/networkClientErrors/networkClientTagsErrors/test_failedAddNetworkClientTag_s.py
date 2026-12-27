"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedAddNetworkClientTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddNetworkClientTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddNetworkClientTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddNetworkClientTag
    target = NetworkClientTarget()
