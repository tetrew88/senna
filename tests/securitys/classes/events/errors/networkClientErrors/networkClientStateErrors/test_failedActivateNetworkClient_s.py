"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedActivateNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateNetworkClient
    target = NetworkClientTarget()
