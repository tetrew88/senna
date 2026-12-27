"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedUnregisterNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterNetworkClient
    target = NetworkClientTarget()
