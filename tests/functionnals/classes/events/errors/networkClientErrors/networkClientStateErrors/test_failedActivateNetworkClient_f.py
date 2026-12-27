"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.failedActivateNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateNetworkClient
    target = NetworkClientTarget()
