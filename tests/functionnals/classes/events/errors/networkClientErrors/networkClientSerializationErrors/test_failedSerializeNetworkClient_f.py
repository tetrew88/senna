"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.failedSerializeNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeNetworkClient
    target = NetworkClientTarget()
