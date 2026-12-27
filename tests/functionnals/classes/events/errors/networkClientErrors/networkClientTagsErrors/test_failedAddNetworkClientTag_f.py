"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedAddNetworkClientTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddNetworkClientTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddNetworkClientTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddNetworkClientTag
    target = NetworkClientTarget()
