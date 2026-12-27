"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedLockNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockNetworkClient
    target = NetworkClientTarget()
