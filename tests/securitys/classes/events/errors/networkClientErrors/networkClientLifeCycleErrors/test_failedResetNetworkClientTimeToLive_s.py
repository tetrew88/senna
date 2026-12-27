"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedResetNetworkClientTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetNetworkClientTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetNetworkClientTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetNetworkClientTimeToLive
    target = NetworkClientTarget()
