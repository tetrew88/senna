"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedUpdateNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkClient
    target = NetworkClientTarget()
