"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedUnlockNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockNetworkClient
    target = NetworkClientTarget()
