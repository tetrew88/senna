"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedUpdateNetworkClientTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkClientTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkClientTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkClientTimeToLive
    target = NetworkClientTarget()
