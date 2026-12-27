"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedAcceptNetworkServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAcceptNetworkServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAcceptNetworkServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAcceptNetworkServerClient
    target = NetworkServerTarget()
