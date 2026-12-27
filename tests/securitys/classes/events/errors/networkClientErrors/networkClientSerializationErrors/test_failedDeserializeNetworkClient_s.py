"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.failedDeserializeNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeNetworkClient
    target = NetworkClientTarget()
