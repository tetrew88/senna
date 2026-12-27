"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedUnregisterNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterNetworkClient
    target = NetworkClientTarget()
