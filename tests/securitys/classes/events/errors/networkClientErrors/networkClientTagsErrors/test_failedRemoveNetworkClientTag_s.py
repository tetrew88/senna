"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedRemoveNetworkClientTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveNetworkClientTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveNetworkClientTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveNetworkClientTag
    target = NetworkClientTarget()
