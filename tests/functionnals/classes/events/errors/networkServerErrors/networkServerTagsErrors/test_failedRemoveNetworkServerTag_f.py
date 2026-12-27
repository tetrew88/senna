"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedRemoveNetworkServerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveNetworkServerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveNetworkServerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveNetworkServerTag
    target = NetworkServerTarget()
