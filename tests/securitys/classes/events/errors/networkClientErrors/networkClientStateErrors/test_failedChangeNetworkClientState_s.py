"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedChangeNetworkClientState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNetworkClientState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNetworkClientState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNetworkClientState
    target = NetworkClientTarget()
