"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedSaveNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveNetworkClient
    target = NetworkClientTarget()
