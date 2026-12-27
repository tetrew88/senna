"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedUpdateNetworkClientTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkClientTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkClientTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkClientTags
    target = NetworkClientTarget()
