"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStopNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopNetworkClient
    target = NetworkClientTarget()
