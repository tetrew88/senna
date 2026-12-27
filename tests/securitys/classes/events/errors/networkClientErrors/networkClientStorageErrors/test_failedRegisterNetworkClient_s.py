"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedRegisterNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterNetworkClient
    target = NetworkClientTarget()
