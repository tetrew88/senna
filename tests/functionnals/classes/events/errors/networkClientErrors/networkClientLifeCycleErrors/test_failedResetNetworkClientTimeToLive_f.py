"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedResetNetworkClientTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetNetworkClientTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetNetworkClientTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetNetworkClientTimeToLive
    target = NetworkClientTarget()
