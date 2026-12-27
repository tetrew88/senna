"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedDisableNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableNetworkClient
    target = NetworkClientTarget()
