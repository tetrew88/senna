"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedConnectNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedConnectNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedConnectNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedConnectNetworkClient
    target = NetworkClientTarget()
