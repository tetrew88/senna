"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedInitializeNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeNetworkClient
    target = NetworkClientTarget()
