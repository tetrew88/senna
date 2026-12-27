"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedChangeNetworkClientPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNetworkClientPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNetworkClientPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNetworkClientPriority
    target = NetworkClientTarget()
