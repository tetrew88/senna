"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedRegisterNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterNetworkClient
    target = NetworkClientTarget()
