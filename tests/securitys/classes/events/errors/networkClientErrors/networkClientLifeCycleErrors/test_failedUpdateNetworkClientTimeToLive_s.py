"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedUpdateNetworkClientTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkClientTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkClientTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkClientTimeToLive
    target = NetworkClientTarget()
