"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedLockNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockNetworkClient
    target = NetworkClientTarget()
