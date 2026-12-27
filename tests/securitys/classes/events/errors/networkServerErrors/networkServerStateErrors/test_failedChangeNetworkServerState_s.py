"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedChangeNetworkServerState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNetworkServerState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNetworkServerState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNetworkServerState
    target = NetworkServerTarget()
