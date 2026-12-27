"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedUnlockNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockNetworkClient
    target = NetworkClientTarget()
