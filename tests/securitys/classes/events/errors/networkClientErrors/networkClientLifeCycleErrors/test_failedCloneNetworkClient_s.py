"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedCloneNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneNetworkClient
    target = NetworkClientTarget()
