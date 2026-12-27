"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedUpdateNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkClient
    target = NetworkClientTarget()
