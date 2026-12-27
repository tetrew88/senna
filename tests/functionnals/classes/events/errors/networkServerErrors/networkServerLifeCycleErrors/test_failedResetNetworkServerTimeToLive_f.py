"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedResetNetworkServerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetNetworkServerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetNetworkServerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetNetworkServerTimeToLive
    target = NetworkServerTarget()
