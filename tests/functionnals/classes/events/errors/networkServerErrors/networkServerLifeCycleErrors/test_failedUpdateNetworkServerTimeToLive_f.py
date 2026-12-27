"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedUpdateNetworkServerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkServerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkServerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkServerTimeToLive
    target = NetworkServerTarget()
