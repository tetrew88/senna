"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStartNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartNetworkClient
    target = NetworkClientTarget()
