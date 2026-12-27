"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedAddNetworkServerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddNetworkServerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddNetworkServerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddNetworkServerTag
    target = NetworkServerTarget()
