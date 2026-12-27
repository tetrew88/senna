"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedChangeNetworkServerState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNetworkServerState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNetworkServerState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNetworkServerState
    target = NetworkServerTarget()
