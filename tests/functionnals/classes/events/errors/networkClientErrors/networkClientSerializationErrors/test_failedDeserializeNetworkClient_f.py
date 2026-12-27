"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.failedDeserializeNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeNetworkClient
    target = NetworkClientTarget()
