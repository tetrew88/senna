"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedUpdateNetworkServerTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkServerTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkServerTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkServerTags
    target = NetworkServerTarget()
