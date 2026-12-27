"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedLoadNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadNetworkClient
    target = NetworkClientTarget()
