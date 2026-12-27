"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.failedSerializeNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeNetworkClient
    target = NetworkClientTarget()
