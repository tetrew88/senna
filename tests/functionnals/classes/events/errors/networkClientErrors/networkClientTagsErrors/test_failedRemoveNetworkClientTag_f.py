"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedRemoveNetworkClientTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveNetworkClientTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveNetworkClientTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveNetworkClientTag
    target = NetworkClientTarget()
