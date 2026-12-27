"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedCreateNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateNetworkClient
    target = NetworkClientTarget()
